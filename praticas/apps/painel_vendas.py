# Painel de vendas da Rede Brasa, uma rede de varejo fictícia.
# Para abrir no computador: streamlit run nome_deste_arquivo.py (ou no navegador, com o stlite).
# Os dados são sintéticos, gerados aqui mesmo com semente fixa.
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Painel de vendas", layout="wide")

# Parâmetros da empresa fictícia
CATEGORIAS = {"Eletrônicos": (25, 600), "Casa": (25, 180), "Moda": (30, 120),
              "Esporte": (20, 200), "Beleza": (20, 70), "Brinquedos": (20, 110)}
LOJAS = {"São Paulo": ("Sudeste", 1.6), "Rio de Janeiro": ("Sudeste", 1.3),
         "Belo Horizonte": ("Sudeste", 1.0), "Curitiba": ("Sul", 0.9),
         "Porto Alegre": ("Sul", 0.8), "Salvador": ("Nordeste", 0.8),
         "Recife": ("Nordeste", 0.7), "Brasília": ("Centro-Oeste", 0.9)}
FATOR_MES = [0.85, 0.80, 0.90, 0.90, 1.05, 0.95, 0.95, 0.95, 0.95, 1.00, 1.15, 1.45]
FATOR_DIA = [0.85, 0.85, 0.90, 0.95, 1.15, 1.35, 0.95]        # segunda a domingo
BLACK_FRIDAY = pd.to_datetime(["2024-11-29", "2025-11-28"])
MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]
CORES = px.colors.qualitative.Safe                             # paleta segura para daltonismo


def brl_curto(valor):
    """R$ 12,3 mi, R$ 350 mil ou R$ 335,40."""
    if abs(valor) >= 1e6:
        return f"R$ {valor / 1e6:.1f} mi".replace(".", ",")
    if abs(valor) >= 1e3:
        return f"R$ {valor / 1e3:.0f} mil"
    return f"R$ {valor:.2f}".replace(".", ",")


def pct(fracao, sinal=False):
    """0.153 -> '15,3%' (ou '+15,3%' com sinal=True)."""
    return (f"{fracao * 100:+.1f}%" if sinal else f"{fracao * 100:.1f}%").replace(".", ",")


def inteiro(n):
    return f"{n:,.0f}".replace(",", ".")


def rotulo(periodo):
    return f"{MESES[periodo.month - 1]}/{periodo.year}"


def estilo(fig):
    """Padrão dos gráficos: vírgula decimal, ponto de milhar e margens enxutas."""
    fig.update_layout(separators=",.", margin=dict(t=50, l=10, r=10, b=10), legend_title_text="")
    return fig


@st.cache_data
def gerar_dados(semente=42):
    """Gera dois anos de pedidos (tabela fato) já unidos às dimensões."""
    rng = np.random.default_rng(semente)
    # dimensão produto: 140 itens, popularidade desigual (lei de potência)
    produtos = pd.concat([pd.DataFrame({
        "produto": [f"{cat[:3].upper()}-{i + 1:02d}" for i in range(n)], "categoria": cat,
        "preco": (preco * rng.lognormal(0, 0.35, size=n)).round(2)})
        for cat, (n, preco) in CATEGORIAS.items()], ignore_index=True)
    peso = 1 / (rng.permutation(len(produtos)) + 10) ** 1.2
    produtos["peso"] = peso / peso.sum()
    # dimensão loja
    lojas = pd.DataFrame([(nome, reg, porte) for nome, (reg, porte) in LOJAS.items()],
                         columns=["loja", "regiao", "porte"])
    # dimensão calendário, com o efeito de datas especiais
    cal = pd.DataFrame({"data": pd.date_range("2024-01-01", "2025-12-31", freq="D")})
    d = cal["data"]
    evento = np.ones(len(cal))
    evento[(d.dt.month == 12) & d.dt.day.between(15, 24)] = 1.4   # semana do Natal
    evento[(d - pd.Timedelta(days=1)).isin(BLACK_FRIDAY)
           | (d - pd.Timedelta(days=2)).isin(BLACK_FRIDAY)] = 1.6  # fim de semana da Black Friday
    evento[d.isin(BLACK_FRIDAY)] = 4.0
    evento[((d.dt.month == 1) & (d.dt.day == 1)) | ((d.dt.month == 12) & (d.dt.day == 25))] = 0.15  # lojas fechadas
    cal["fator"] = (d.dt.month.map(lambda m: FATOR_MES[m - 1]) * d.dt.dayofweek.map(lambda k: FATOR_DIA[k])
                    * (1 + 0.12 * (d - d.iloc[0]).dt.days / 365) * evento)
    # grade dia x loja: pedidos esperados e sorteados (Poisson)
    grade = cal.merge(lojas, how="cross")
    turismo = grade["regiao"].eq("Nordeste") & grade["data"].dt.month.isin([1, 2, 7])
    lam = 8.5 * grade["porte"] * grade["fator"] * np.where(turismo, 1.35, 1.0)
    fato = grade.loc[grade.index.repeat(rng.poisson(lam)), ["data", "loja"]].reset_index(drop=True)
    # canal, produto, quantidade e valor de cada pedido
    eh_bf = fato["data"].isin(BLACK_FRIDAY).to_numpy()
    ano = fato["data"].dt.year.to_numpy()
    p_online = 0.22 + 0.08 * (ano == 2025) + 0.25 * eh_bf
    fato["canal"] = np.where(rng.random(len(fato)) < p_online, "Online", "Loja física")
    idx = rng.choice(len(produtos), size=len(fato), p=produtos["peso"])
    eletro = np.flatnonzero(produtos["categoria"].eq("Eletrônicos"))
    troca = eh_bf & (rng.random(len(fato)) < 0.35)               # Black Friday puxa eletrônicos
    p_eletro = produtos["peso"].to_numpy()[eletro]
    idx[troca] = rng.choice(eletro, size=troca.sum(), p=p_eletro / p_eletro.sum())
    fato["produto"] = produtos["produto"].to_numpy()[idx]
    fato["quantidade"] = rng.choice([1, 2, 3], size=len(fato), p=[0.70, 0.22, 0.08])
    reajuste = np.where(ano == 2025, 1.04, 1.0)                  # preços 4% maiores em 2025
    desconto = np.where(eh_bf, 0.80, 1.0)                        # 20% de desconto na Black Friday
    fato["valor"] = (produtos["preco"].to_numpy()[idx] * reajuste * desconto * fato["quantidade"]).round(2)
    # junta as dimensões para a análise
    vendas = (fato.merge(produtos[["produto", "categoria"]], on="produto", validate="many_to_one")
                  .merge(lojas[["loja", "regiao"]], on="loja", validate="many_to_one"))
    vendas["mes_ref"] = vendas["data"].dt.to_period("M")
    return vendas


# ---------------- Título e filtros ----------------
st.title("Painel de vendas (dados fictícios)")
st.caption("Dados sintéticos da Rede Brasa, uma empresa fictícia de varejo, gerados no próprio app. "
           "Nenhum número aqui representa uma empresa real.")

vendas = gerar_dados()
meses = sorted(vendas["mes_ref"].unique())
periodos = {rotulo(p): p for p in meses}

with st.sidebar:
    st.header("Filtros")
    ini, fim = st.select_slider("Período", options=list(periodos), value=("jan/2025", "dez/2025"), key="periodo")
    todas_lojas = list(LOJAS)
    lojas = st.multiselect("Lojas", todas_lojas, default=todas_lojas, key="lojas")
    canais = st.multiselect("Canal", ["Loja física", "Online"], default=["Loja física", "Online"], key="canais")
    categorias = st.multiselect("Categoria", list(CATEGORIAS), default=list(CATEGORIAS), key="categorias")

if not (lojas and canais and categorias):
    st.warning("Escolha pelo menos uma opção em cada filtro.")
    st.stop()

p_ini, p_fim = periodos[ini], periodos[fim]
base = vendas[vendas["loja"].isin(lojas) & vendas["canal"].isin(canais) & vendas["categoria"].isin(categorias)]
atual = base[(base["mes_ref"] >= p_ini) & (base["mes_ref"] <= p_fim)]
tem_anterior = (p_ini - 12) >= meses[0]                       # o mesmo período um ano antes existe?
anterior = base[(base["mes_ref"] >= p_ini - 12) & (base["mes_ref"] <= p_fim - 12)]

# ---------------- Indicadores ----------------
def indicadores(df):
    """Indicadores sempre calculados a partir de somas e contagens (nunca média de médias)."""
    fat, ped = df["valor"].sum(), len(df)
    online = df.loc[df["canal"] == "Online", "valor"].sum()
    return {"fat": fat, "ped": ped, "ticket": fat / ped if ped else 0.0, "online": online / fat if fat else 0.0}


ind = indicadores(atual)
ref = indicadores(anterior) if tem_anterior else None


def variacao(chave):
    if ref is None or ref[chave] == 0:
        return None
    if chave == "online":                                       # diferença em pontos percentuais
        return f"{(ind[chave] - ref[chave]) * 100:+.1f}".replace(".", ",") + " p.p."
    return pct(ind[chave] / ref[chave] - 1, sinal=True)


c1, c2, c3, c4 = st.columns(4)
c1.metric("Faturamento", brl_curto(ind["fat"]), variacao("fat"))
c2.metric("Pedidos", inteiro(ind["ped"]), variacao("ped"))
c3.metric("Ticket médio", brl_curto(ind["ticket"]), variacao("ticket"))
c4.metric("Participação do online", pct(ind["online"]), variacao("online"))
st.caption(f"Período: {ini} a {fim}. " + ("Variação contra o mesmo período do ano anterior." if tem_anterior
           else "Sem variação: não há dados do mesmo período no ano anterior."))

# ---------------- Gráficos e tabela ----------------
aba1, aba2, aba3, aba4 = st.tabs(["Evolução", "Lojas e categorias", "Produtos", "Tabela"])

with aba1:
    mensal = atual.groupby("mes_ref")["valor"].sum()
    graf = pd.DataFrame({"Mês": [rotulo(p) for p in mensal.index], "Faturamento": mensal.to_numpy(),
                         "Série": "Período selecionado"})
    if tem_anterior:
        ant = anterior.groupby("mes_ref")["valor"].sum()
        graf = pd.concat([graf, pd.DataFrame({"Mês": [rotulo(p + 12) for p in ant.index],
                                              "Faturamento": ant.to_numpy(), "Série": "Um ano antes"})])
    fig = px.line(graf, x="Mês", y="Faturamento", color="Série", markers=True, template="plotly_white",
                  color_discrete_sequence=["#1f6f8b", "#9aa5b1"], height=400,
                  title="Faturamento mensal, comparado ao mesmo mês do ano anterior")
    st.plotly_chart(estilo(fig))

with aba2:
    col_a, col_b = st.columns(2)
    por_loja = atual.groupby(["loja", "regiao"], as_index=False)["valor"].sum().sort_values("valor")
    fig = px.bar(por_loja, x="valor", y="loja", color="regiao", orientation="h", template="plotly_white",
                 color_discrete_sequence=CORES, height=420, title="Faturamento por loja",
                 labels={"valor": "Faturamento (R$)", "loja": "", "regiao": "Região"})
    fig.update_yaxes(categoryorder="total ascending")
    col_a.plotly_chart(estilo(fig))
    por_cat = atual.groupby(["categoria", "canal"], as_index=False)["valor"].sum()
    fig = px.bar(por_cat, x="categoria", y="valor", color="canal", template="plotly_white",
                 color_discrete_sequence=["#1f6f8b", "#e0a458"], height=420,
                 title="Faturamento por categoria e canal",
                 labels={"valor": "Faturamento (R$)", "categoria": "", "canal": "Canal"})
    fig.update_xaxes(categoryorder="total descending")
    col_b.plotly_chart(estilo(fig))

with aba3:
    fat_prod = atual.groupby(["produto", "categoria"], as_index=False)["valor"].sum()
    fat_prod = fat_prod.sort_values("valor", ascending=False)
    acumulado = fat_prod["valor"].cumsum() / fat_prod["valor"].sum()
    n_80 = int((acumulado < 0.80).sum()) + 1
    st.markdown(f"**{n_80} de {len(fat_prod)} produtos** fazem 80% do faturamento do recorte escolhido.")
    fig = px.bar(fat_prod.head(15), x="produto", y="valor", color="categoria", template="plotly_white",
                 color_discrete_sequence=CORES, height=400, title="Os 15 produtos que mais faturaram",
                 labels={"valor": "Faturamento (R$)", "produto": "", "categoria": "Categoria"})
    fig.update_xaxes(categoryorder="total descending")
    st.plotly_chart(estilo(fig))

with aba4:
    tab = atual.groupby("loja").agg(fat=("valor", "sum"), ped=("valor", "size"))
    tab = tab.sort_values("fat", ascending=False)
    saida = pd.DataFrame({"Loja": tab.index, "Faturamento": tab["fat"].map(brl_curto),
                          "Pedidos": tab["ped"].map(inteiro),
                          "Ticket médio": (tab["fat"] / tab["ped"]).map(brl_curto),
                          "Participação": (tab["fat"] / tab["fat"].sum()).map(pct)})
    if tem_anterior:
        fat_ant = anterior.groupby("loja")["valor"].sum().reindex(tab.index)
        saida["Variação"] = (tab["fat"] / fat_ant - 1).map(lambda v: pct(v, sinal=True))
    st.dataframe(saida, hide_index=True)
    csv = tab.rename(columns={"fat": "faturamento", "ped": "pedidos"}).to_csv(sep=";", decimal=",")
    st.download_button("Baixar tabela (CSV)", csv.encode("utf-8"), "resumo_por_loja.csv", "text/csv")
