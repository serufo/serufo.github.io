"""
Recursos do Streamlit — app de demonstração (em português do Brasil).

Um único arquivo, com dados sintéticos gerados aqui mesmo, para rodar tanto
com `streamlit run streamlit_app.py` quanto no navegador com o stlite
(Streamlit em WebAssembly). Usa apenas APIs disponíveis no Streamlit 1.45+.
"""

import datetime as dt
import time
import unicodedata

import altair as alt
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Recursos do Streamlit",
    page_icon="🎈",
    layout="wide",
)

SEMENTE = 42


# ---------------------------------------------------------------------------
# Utilitários
# ---------------------------------------------------------------------------
def ver_codigo(codigo: str) -> None:
    """Mostra o código mínimo de uma demonstração dentro de um expander."""
    with st.expander("Ver o código", icon=":material/code:"):
        st.code(codigo.strip("\n"), language="python")


def numero_br(valor: float, casas: int = 0) -> str:
    """Formata números no padrão brasileiro (1.234,5)."""
    texto = f"{valor:,.{casas}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def cabecalho(titulo: str, subtitulo: str) -> None:
    st.title(titulo)
    st.caption(subtitulo)


@st.cache_data
def dados_mensais() -> pd.DataFrame:
    """Atendimentos mensais sintéticos de três setores (formato largo)."""
    rng = np.random.default_rng(SEMENTE)
    meses = pd.date_range("2026-01-01", periods=12, freq="MS")
    base = np.array([420, 310, 180])
    sazonal = 1 + 0.15 * np.sin(np.linspace(0, 2 * np.pi, 12))
    valores = (base[None, :] * sazonal[:, None]) + rng.normal(0, 18, (12, 3))
    df = pd.DataFrame(
        valores.round().astype(int),
        columns=["Clínica geral", "Pediatria", "Saúde mental"],
    )
    df.insert(0, "Mês", meses)
    return df


CAPITAIS = pd.DataFrame(
    {
        "Capital": [
            "Brasília", "São Paulo", "Rio de Janeiro", "Belo Horizonte",
            "Salvador", "Recife", "Fortaleza", "Manaus", "Belém",
            "Porto Alegre", "Curitiba", "Goiânia",
        ],
        "lat": [
            -15.7939, -23.5505, -22.9068, -19.9167, -12.9714, -8.0476,
            -3.7319, -3.1190, -1.4558, -30.0346, -25.4284, -16.6869,
        ],
        "lon": [
            -47.8828, -46.6333, -43.1729, -43.9345, -38.5014, -34.8770,
            -38.5267, -60.0217, -48.4902, -51.2177, -49.2733, -49.2648,
        ],
    }
)


# ---------------------------------------------------------------------------
# 1. Início
# ---------------------------------------------------------------------------
def pagina_inicio():
    st.title("🎈 Recursos do Streamlit")
    st.markdown(
        "#### Um tour prático, página por página, com exemplos funcionando "
        "e o código mínimo de cada recurso."
    )

    col1, col2, col3 = st.columns(3)
    with col1.container(border=True):
        st.markdown("**:material/description: O que é**")
        st.write(
            "Uma biblioteca Python que transforma **um script** em um "
            "**app web interativo**, sem precisar escrever HTML, CSS ou JavaScript."
        )
    with col2.container(border=True):
        st.markdown("**:material/replay: Como funciona**")
        st.write(
            "O script roda **de cima a baixo** a cada interação. "
            "Mexeu num widget? O Streamlit executa tudo de novo com o novo valor."
        )
    with col3.container(border=True):
        st.markdown("**:material/school: Como usar este app**")
        st.write(
            "Escolha uma página no menu lateral, mexa nos exemplos e abra "
            "**Ver o código** para ver as linhas que produzem cada recurso."
        )

    st.subheader("O menor app possível")
    c1, c2 = st.columns([3, 2])
    with c1:
        st.code(
            'import streamlit as st\n\n'
            'st.title("Olá, saúde digital!")\n'
            'nome = st.text_input("Seu nome")\n'
            'if nome:\n'
            '    st.success(f"Bem-vindo(a), {nome}!")',
            language="python",
        )
        st.caption("Salve como app.py e rode no terminal: `streamlit run app.py`")
    with c2.container(border=True):
        st.markdown("**Resultado**")
        nome = st.text_input("Seu nome", key="inicio_nome", placeholder="Digite aqui")
        if nome:
            st.success(f"Bem-vindo(a), {nome}!")

    st.divider()
    st.subheader("Índice das páginas")
    itens = [
        (PG_TEXTO, "Títulos, markdown, cores, fórmulas, código, imagem e áudio gerados com numpy."),
        (PG_DADOS, "Métricas, tabelas com barras de progresso e reais, editor de dados e JSON."),
        (PG_GRAFICOS, "Gráficos nativos, mapa, Plotly e Altair com os mesmos dados."),
        (PG_ENTRADAS, "Todos os widgets de entrada e um painel com os valores escolhidos."),
        (PG_LAYOUT, "Barra lateral, colunas, abas, expander, contêiner, popover e st.empty."),
        (PG_ESTADO, "session_state, callbacks, formulários e cache de dados."),
        (PG_STATUS, "Mensagens, erros, progresso, spinner, status, toast e balões."),
        (PG_CHAT, "Interface de chat com um assistente de regras simples."),
        (PG_PAINEL, "Mini painel de uma unidade de saúde fictícia, com filtros e download."),
    ]
    colunas = st.columns(3)
    for i, (pagina, descricao) in enumerate(itens):
        with colunas[i % 3].container(border=True):
            st.page_link(pagina)
            st.caption(descricao)

    st.info(
        "Todos os dados deste app são **sintéticos**, gerados com numpy "
        "dentro do próprio app. Nada é gravado e nenhum dado real é usado.",
        icon=":material/info:",
    )


# ---------------------------------------------------------------------------
# 2. Texto e mídia
# ---------------------------------------------------------------------------
def pagina_texto():
    cabecalho("Texto e mídia", "Como escrever, formatar e exibir imagens e sons.")

    col1, col2 = st.columns(2)
    with col1.container(border=True):
        st.header("Um cabeçalho (header)")
        st.subheader("Um subcabeçalho (subheader)")
        st.markdown(
            "Markdown com **negrito**, *itálico*, `código em linha` e listas:\n"
            "- triagem\n- consulta\n- retorno"
        )
        st.caption("Uma legenda (caption) para notas e fontes.")
        ver_codigo(
            """
st.title("Título da página")
st.header("Um cabeçalho")
st.subheader("Um subcabeçalho")
st.markdown("Markdown com **negrito**, *itálico* e `código`")
st.caption("Uma legenda para notas e fontes")
st.divider()  # linha horizontal
"""
        )

    with col2.container(border=True):
        st.markdown("**Cores, emojis e ícones no markdown**")
        st.markdown(
            "🩺 :blue[texto azul], :green[texto verde], :red[texto vermelho], "
            ":orange[laranja], :violet[violeta] e :rainbow[arco-íris]."
        )
        st.markdown(
            ":blue-background[fundo azul] :green-background[fundo verde] "
            ":orange-background[fundo laranja]"
        )
        st.markdown(
            ":material/favorite: :material/local_hospital: :material/monitoring: "
            "ícones do Material Design"
        )
        ver_codigo(
            """
st.markdown("🩺 :blue[texto azul] e :rainbow[arco-íris]")
st.markdown(":green-background[fundo verde]")
st.markdown(":material/favorite: ícones do Material Design")
"""
        )

    st.divider()

    col3, col4 = st.columns(2)
    with col3.container(border=True):
        st.markdown("**Fórmulas com LaTeX** — regressão logística:")
        st.latex(
            r"P(y=1 \mid x) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots + \beta_n x_n)}}"
        )
        st.markdown("**Índice de massa corporal:**")
        st.latex(r"\text{IMC} = \frac{\text{peso (kg)}}{\text{altura (m)}^2}")
        ver_codigo(
            r"""
st.latex(r"\text{IMC} = \frac{\text{peso (kg)}}{\text{altura (m)}^2}")
"""
        )

    with col4.container(border=True):
        st.markdown("**Blocos de código** com destaque de sintaxe:")
        st.code(
            "def imc(peso, altura):\n    return peso / altura ** 2\n\n"
            "print(round(imc(70, 1.75), 1))  # 22.9",
            language="python",
        )
        st.markdown("**st.write**, o “canivete suíço” que mostra quase tudo:")
        st.write("Texto, números:", 3.14, "e até listas:", ["a", "b"])
        ver_codigo(
            """
st.code("print('olá')", language="python")
st.write("Texto, números:", 3.14, "e listas:", ["a", "b"])
"""
        )

    st.divider()

    col5, col6 = st.columns(2)
    with col5.container(border=True):
        st.markdown("**Imagem gerada com numpy** (nenhum arquivo em disco)")
        h, w = 160, 480
        x = np.linspace(0, 1, w)[None, :]
        y = np.linspace(0, 1, h)[:, None]
        r = (40 + 180 * x) * np.ones_like(y)
        g = (90 + 120 * y) * np.ones_like(x)
        b = 220 - 100 * x * y
        imagem = np.dstack([r, g, b]).clip(0, 255).astype(np.uint8)
        st.image(imagem, caption="Gradiente criado como uma matriz altura × largura × 3 (RGB)")
        ver_codigo(
            """
import numpy as np
h, w = 160, 480
x = np.linspace(0, 1, w)[None, :]
y = np.linspace(0, 1, h)[:, None]
r = (40 + 180 * x) * np.ones_like(y)
g = (90 + 120 * y) * np.ones_like(x)
b = 220 - 100 * x * y
imagem = np.dstack([r, g, b]).clip(0, 255).astype(np.uint8)
st.image(imagem, caption="Gradiente")
"""
        )

    with col6.container(border=True):
        st.markdown("**Áudio gerado com numpy**: um bipe de 440 Hz (nota lá)")
        taxa = 22050
        t = np.linspace(0, 1.0, taxa, endpoint=False)
        envelope = np.minimum(1, 10 * (1 - t)) * np.minimum(1, 20 * t)
        tom = 0.3 * np.sin(2 * np.pi * 440 * t) * envelope
        st.audio(tom, sample_rate=taxa)
        st.caption("Útil, por exemplo, para sonificar um sinal fisiológico.")
        ver_codigo(
            """
taxa = 22050
t = np.linspace(0, 1.0, taxa, endpoint=False)
tom = 0.3 * np.sin(2 * np.pi * 440 * t)
st.audio(tom, sample_rate=taxa)
"""
        )


# ---------------------------------------------------------------------------
# 3. Dados
# ---------------------------------------------------------------------------
def pagina_dados():
    cabecalho("Dados", "Métricas, tabelas, editor de dados e JSON.")

    st.subheader("Cartões de métricas com variação (st.metric)")
    m1, m2, m3, m4 = st.columns(4)
    with m1.container(border=True):
        st.metric("Atendimentos no mês", numero_br(1284), "+8%")
    with m2.container(border=True):
        st.metric("Tempo médio de espera", "23 min", "-4 min", delta_color="inverse")
    with m3.container(border=True):
        st.metric("Satisfação", "4,6 / 5", "+0,2")
    with m4.container(border=True):
        st.metric("Faltas", "7,1%", "+1,3 p.p.", delta_color="inverse")
    st.caption(
        "Em “espera” e “faltas”, subir é ruim: `delta_color=\"inverse\"` pinta o aumento de vermelho."
    )
    ver_codigo(
        """
col1, col2 = st.columns(2)
with col1.container(border=True):
    st.metric("Atendimentos no mês", "1.284", "+8%")
with col2.container(border=True):
    st.metric("Tempo médio de espera", "23 min", "-4 min", delta_color="inverse")
"""
    )

    st.divider()
    st.subheader("Tabela interativa com column_config (st.dataframe)")
    rng = np.random.default_rng(SEMENTE)
    unidades = ["UBS Centro", "UBS Norte", "UBS Sul", "UBS Leste", "UBS Oeste"]
    tabela = pd.DataFrame(
        {
            "Unidade": unidades,
            "Atendimentos": rng.integers(600, 1500, 5),
            "Meta atingida (%)": rng.integers(55, 101, 5),
            "Orçamento (R$)": rng.uniform(80_000, 250_000, 5).round(2),
            "Últimas 12 semanas": [rng.integers(40, 120, 12).tolist() for _ in unidades],
        }
    )
    st.dataframe(
        tabela,
        hide_index=True,
        column_config={
            "Atendimentos": st.column_config.NumberColumn(format="%d"),
            "Meta atingida (%)": st.column_config.ProgressColumn(
                min_value=0, max_value=100, format="%d%%",
                help="Percentual da meta mensal",
            ),
            "Orçamento (R$)": st.column_config.NumberColumn(format="R$ %.2f"),
            "Últimas 12 semanas": st.column_config.LineChartColumn(y_min=0, y_max=130),
        },
    )
    st.caption("Clique no cabeçalho para ordenar; passe o mouse sobre a tabela para buscar, ampliar e baixar.")
    ver_codigo(
        """
st.dataframe(
    tabela,
    hide_index=True,
    column_config={
        "Meta atingida (%)": st.column_config.ProgressColumn(
            min_value=0, max_value=100, format="%d%%"),
        "Orçamento (R$)": st.column_config.NumberColumn(format="R$ %.2f"),
        "Últimas 12 semanas": st.column_config.LineChartColumn(y_min=0),
    },
)
"""
    )

    st.divider()
    st.subheader("Editor de dados que reage à edição (st.data_editor)")
    st.write("Edite quantidades e preços, ou adicione linhas: o resumo ao lado é recalculado na hora.")
    pedido = pd.DataFrame(
        {
            "Item": ["Luvas (caixa)", "Máscaras N95", "Álcool 70% (litro)", "Seringas 5 ml"],
            "Categoria": ["EPI", "EPI", "Higiene", "Material"],
            "Quantidade": [10, 20, 15, 100],
            "Preço unitário": [32.90, 4.50, 9.80, 0.65],
        }
    )
    c1, c2 = st.columns([3, 1])
    with c1:
        editado = st.data_editor(
            pedido,
            num_rows="dynamic",
            hide_index=True,
            key="editor_pedido",
            column_config={
                "Categoria": st.column_config.SelectboxColumn(
                    options=["EPI", "Higiene", "Material", "Medicamento"]
                ),
                "Quantidade": st.column_config.NumberColumn(min_value=0, step=1),
                "Preço unitário": st.column_config.NumberColumn(format="R$ %.2f", min_value=0),
            },
        )
    with c2.container(border=True):
        qtd = pd.to_numeric(editado["Quantidade"], errors="coerce").fillna(0)
        preco = pd.to_numeric(editado["Preço unitário"], errors="coerce").fillna(0)
        total = float((qtd * preco).sum())
        st.metric("Itens", int(len(editado)))
        st.metric("Unidades", numero_br(float(qtd.sum())))
        st.metric("Total do pedido", f"R$ {numero_br(total, 2)}")
    ver_codigo(
        """
editado = st.data_editor(pedido, num_rows="dynamic", hide_index=True)
total = (editado["Quantidade"] * editado["Preço unitário"]).sum()
st.metric("Total do pedido", f"R$ {total:.2f}")
"""
    )

    st.divider()
    c3, c4 = st.columns(2)
    with c3:
        st.subheader("JSON (st.json)")
        st.json(
            {
                "paciente_id": "SINT-0001",
                "idade": 54,
                "comorbidades": ["hipertensão", "diabetes tipo 2"],
                "sinais_vitais": {"pa": "130/85", "fc": 78, "spo2": 97},
            },
            expanded=True,
        )
        st.caption("Registro fictício.")
        ver_codigo('st.json({"idade": 54, "comorbidades": ["hipertensão"]})')
    with c4:
        st.subheader("Tabela estática (st.table)")
        st.table(
            pd.DataFrame(
                {
                    "Classificação": ["Vermelho", "Laranja", "Amarelo", "Verde", "Azul"],
                    "Prioridade": [
                        "Emergência", "Muito urgente", "Urgente", "Pouco urgente", "Não urgente",
                    ],
                    "Tempo-alvo": ["Imediato", "10 min", "60 min", "120 min", "240 min"],
                }
            ).set_index("Classificação")
        )
        st.caption("st.table não tem rolagem nem ordenação: bom para tabelas curtas e fixas.")
        ver_codigo("st.table(df)")


# ---------------------------------------------------------------------------
# 4. Gráficos
# ---------------------------------------------------------------------------
def pagina_graficos():
    cabecalho("Gráficos", "Os mesmos dados em gráficos nativos, Plotly e Altair.")
    largo = dados_mensais()
    longo = largo.melt(id_vars="Mês", var_name="Setor", value_name="Atendimentos")

    with st.expander("Os dados usados nesta página (sintéticos)"):
        st.dataframe(largo, hide_index=True)

    aba_nat, aba_plotly, aba_altair, aba_comp = st.tabs(
        ["📈 Nativos", "🟦 Plotly", "🟩 Altair", "🧭 Quando usar cada um"]
    )

    with aba_nat:
        st.markdown("Uma linha de código cada, sem configuração.")
        c1, c2 = st.columns(2)
        with c1.container(border=True):
            st.markdown("**st.line_chart**")
            st.line_chart(largo, x="Mês")
        with c2.container(border=True):
            st.markdown("**st.bar_chart**")
            st.bar_chart(largo, x="Mês")
        c3, c4 = st.columns(2)
        with c3.container(border=True):
            st.markdown("**st.area_chart**")
            st.area_chart(largo, x="Mês")
        with c4.container(border=True):
            st.markdown("**st.scatter_chart**")
            st.scatter_chart(longo, x="Mês", y="Atendimentos", color="Setor")
        ver_codigo(
            """
st.line_chart(df, x="Mês")
st.bar_chart(df, x="Mês")
st.area_chart(df, x="Mês")
st.scatter_chart(df_longo, x="Mês", y="Atendimentos", color="Setor")
"""
        )

        st.markdown("**st.map** — capitais brasileiras")
        st.map(CAPITAIS, latitude="lat", longitude="lon", size=40000, color="#e4572e", zoom=3)
        ver_codigo(
            """
capitais = pd.DataFrame({
    "Capital": ["Brasília", "São Paulo", "Belo Horizonte"],
    "lat": [-15.7939, -23.5505, -19.9167],
    "lon": [-47.8828, -46.6333, -43.9345],
})
st.map(capitais, latitude="lat", longitude="lon", size=40000, color="#e4572e")
"""
        )

    with aba_plotly:
        st.markdown(
            "Interativo por padrão: zoom, informações ao passar o mouse e "
            "clique na legenda para esconder séries."
        )
        c1, c2 = st.columns(2)
        with c1:
            fig = px.line(
                longo, x="Mês", y="Atendimentos", color="Setor", markers=True,
                title="Atendimentos por mês",
            )
            fig.update_layout(legend_title_text="", hovermode="x unified")
            st.plotly_chart(fig)
        with c2:
            totais = longo.groupby("Setor", as_index=False)["Atendimentos"].sum()
            fig2 = px.bar(
                totais.sort_values("Atendimentos"), x="Atendimentos", y="Setor",
                orientation="h", text_auto=True, color="Setor",
                title="Total no ano por setor",
            )
            fig2.update_layout(showlegend=False)
            st.plotly_chart(fig2)
        fig3 = px.box(
            longo, x="Setor", y="Atendimentos", color="Setor", points="all",
            title="Distribuição mensal por setor",
        )
        fig3.update_layout(showlegend=False)
        st.plotly_chart(fig3)
        ver_codigo(
            """
import plotly.express as px
fig = px.line(df_longo, x="Mês", y="Atendimentos", color="Setor", markers=True)
fig.update_layout(hovermode="x unified")
st.plotly_chart(fig)
"""
        )

    with aba_altair:
        st.markdown("Gramática de gráficos declarativa. Clique na legenda para destacar um setor.")
        selecao = alt.selection_point(fields=["Setor"], bind="legend")
        grafico = (
            alt.Chart(longo)
            .mark_line(point=True)
            .encode(
                x=alt.X("Mês:T", title="Mês"),
                y=alt.Y("Atendimentos:Q"),
                color=alt.Color("Setor:N"),
                opacity=alt.condition(selecao, alt.value(1), alt.value(0.15)),
                tooltip=["Setor", alt.Tooltip("Mês:T", format="%m/%Y"), "Atendimentos"],
            )
            .add_params(selecao)
            .properties(height=360)
        )
        st.altair_chart(grafico)
        calor = (
            alt.Chart(longo)
            .mark_rect()
            .encode(
                x=alt.X("month(Mês):O", title="Mês"),
                y=alt.Y("Setor:N", title=None),
                color=alt.Color("Atendimentos:Q", scale=alt.Scale(scheme="blues")),
                tooltip=["Setor", "Atendimentos"],
            )
            .properties(height=180, title="Mapa de calor")
        )
        st.altair_chart(calor)
        ver_codigo(
            """
import altair as alt
selecao = alt.selection_point(fields=["Setor"], bind="legend")
grafico = (
    alt.Chart(df_longo).mark_line(point=True)
    .encode(
        x="Mês:T", y="Atendimentos:Q", color="Setor:N",
        opacity=alt.condition(selecao, alt.value(1), alt.value(0.15)),
    )
    .add_params(selecao)
)
st.altair_chart(grafico)
"""
        )

    with aba_comp:
        st.table(
            pd.DataFrame(
                {
                    "Opção": ["Nativos (st.*_chart)", "Plotly", "Altair"],
                    "Quando usar": [
                        "Exploração rápida, protótipos, um gráfico em uma linha.",
                        "Painéis ricos e interativos, mapas, 3D, muitos tipos de gráfico.",
                        "Gráficos declarativos, seleções ligadas, estilo consistente.",
                    ],
                    "Ponto de atenção": [
                        "Pouca personalização.",
                        "Biblioteca maior; mais código para ajustar o visual.",
                        "Curva de aprendizado da gramática; lento com dados muito grandes.",
                    ],
                }
            ).set_index("Opção")
        )


# ---------------------------------------------------------------------------
# 5. Entradas
# ---------------------------------------------------------------------------
def pagina_entradas():
    cabecalho(
        "Entradas (widgets)",
        "Cada widget devolve um valor Python. O painel à direita mostra todos.",
    )

    esquerda, direita = st.columns([2, 1], gap="large")
    valores = {}

    with esquerda:
        st.subheader("Clique e escolha")
        c1, c2, c3 = st.columns(3)
        with c1:
            valores["button"] = st.button("Clique aqui", key="w_botao", icon=":material/touch_app:")
        with c2:
            valores["checkbox"] = st.checkbox("Aceito os termos", key="w_check")
        with c3:
            valores["toggle"] = st.toggle("Lembrete ativado", key="w_toggle")

        valores["radio"] = st.radio(
            "Classificação de risco", ["Verde", "Amarelo", "Vermelho"],
            horizontal=True, key="w_radio",
        )
        c4, c5 = st.columns(2)
        with c4:
            valores["selectbox"] = st.selectbox(
                "Especialidade",
                ["Clínica geral", "Pediatria", "Cardiologia", "Saúde mental"],
                key="w_select",
            )
        with c5:
            valores["multiselect"] = st.multiselect(
                "Sintomas", ["Febre", "Tosse", "Dor de cabeça", "Cansaço", "Falta de ar"],
                default=["Febre"], key="w_multi",
            )

        if hasattr(st, "pills"):
            valores["pills"] = st.pills(
                "Turnos (st.pills)", ["Manhã", "Tarde", "Noite"],
                selection_mode="multi", default=["Manhã"], key="w_pills",
            )
        if hasattr(st, "segmented_control"):
            valores["segmented_control"] = st.segmented_control(
                "Visão (st.segmented_control)", ["Dia", "Semana", "Mês"],
                default="Semana", key="w_seg",
            )
        if hasattr(st, "feedback"):
            st.write("Avalie este exemplo (st.feedback):")
            valores["feedback"] = st.feedback("stars", key="w_feedback")

        st.subheader("Números e intervalos")
        valores["slider"] = st.slider("Idade", 0, 110, 40, key="w_slider")
        valores["slider (intervalo)"] = st.slider(
            "Faixa de pressão sistólica (mmHg)", 70, 220, (110, 140), key="w_slider_int"
        )
        valores["select_slider"] = st.select_slider(
            "Dor (escala verbal)",
            options=["Nenhuma", "Leve", "Moderada", "Intensa", "Insuportável"],
            value="Leve", key="w_sselect",
        )
        valores["number_input"] = st.number_input(
            "Peso (kg)", min_value=0.0, max_value=300.0, value=70.0, step=0.5, key="w_num"
        )

        st.subheader("Texto, datas e cores")
        valores["text_input"] = st.text_input("Nome fictício", "Maria Exemplo", key="w_texto")
        valores["text_area"] = st.text_area(
            "Observações", "Paciente fictício, apenas para demonstração.", key="w_area"
        )
        c6, c7, c8 = st.columns(3)
        with c6:
            valores["date_input"] = st.date_input(
                "Data da consulta", dt.date(2026, 12, 24), format="DD/MM/YYYY", key="w_data"
            )
        with c7:
            valores["time_input"] = st.time_input("Horário", dt.time(9, 30), key="w_hora")
        with c8:
            valores["color_picker"] = st.color_picker("Cor do tema", "#1f77b4", key="w_cor")

        ver_codigo(
            """
idade = st.slider("Idade", 0, 110, 40)
faixa = st.slider("Faixa (mmHg)", 70, 220, (110, 140))   # intervalo
sintomas = st.multiselect("Sintomas", ["Febre", "Tosse"], default=["Febre"])
turnos = st.pills("Turnos", ["Manhã", "Tarde"], selection_mode="multi")
data = st.date_input("Data", format="DD/MM/YYYY")
cor = st.color_picker("Cor", "#1f77b4")
st.write(idade, faixa, sintomas, turnos, data, cor)
"""
        )

    with direita:
        with st.container(border=True):
            st.markdown("#### :material/dashboard: Valores escolhidos")
            st.caption("Atualiza a cada interação, porque o script roda de novo.")
            for nome, valor in valores.items():
                if isinstance(valor, dt.date):
                    valor = valor.strftime("%d/%m/%Y")
                elif isinstance(valor, dt.time):
                    valor = valor.strftime("%H:%M")
                st.markdown(f"**{nome}**: `{valor}`")
            cor = valores.get("color_picker", "#1f77b4")
            st.markdown(
                f"<div style='height:28px;border-radius:6px;background:{cor}'></div>",
                unsafe_allow_html=True,
            )
            if valores.get("button"):
                st.success("O botão devolve True só na execução logo após o clique.")


# ---------------------------------------------------------------------------
# 6. Layout
# ---------------------------------------------------------------------------
def pagina_layout():
    cabecalho("Layout", "Organize a tela com barra lateral, colunas, abas e contêineres.")

    st.sidebar.markdown("### :material/side_navigation: Barra lateral")
    st.sidebar.info("Este bloco foi criado com `st.sidebar` e só aparece nesta página.")
    lado = st.sidebar.slider("Um controle na barra lateral", 1, 10, 5, key="lay_sidebar")
    st.write(f"Valor do controle na barra lateral: **{lado}**")
    ver_codigo(
        """
st.sidebar.info("Texto na barra lateral")
valor = st.sidebar.slider("Controle", 1, 10, 5)
"""
    )

    st.subheader("Colunas (st.columns)")
    c1, c2, c3 = st.columns([1, 2, 1])
    c1.container(border=True).write("Coluna estreita (1)")
    c2.container(border=True).write("Coluna larga (2): as proporções vêm de uma lista")
    c3.container(border=True).write("Coluna estreita (1)")
    ver_codigo(
        """
c1, c2, c3 = st.columns([1, 2, 1])
c1.write("estreita")
c2.write("larga")
"""
    )

    st.subheader("Abas (st.tabs)")
    a1, a2, a3 = st.tabs(["Anamnese", "Exame físico", "Conduta"])
    a1.write("Queixa principal, história da doença atual, antecedentes...")
    a2.write("Sinais vitais, inspeção, ausculta...")
    a3.write("Hipóteses, exames solicitados, orientações...")
    ver_codigo(
        """
a1, a2 = st.tabs(["Anamnese", "Exame físico"])
a1.write("...")
with a2:
    st.write("...")
"""
    )

    c4, c5 = st.columns(2)
    with c4:
        st.subheader("Expander")
        with st.expander("Clique para ver detalhes"):
            st.write("Conteúdo escondido até que a pessoa queira ver.")
        st.subheader("Contêiner com borda")
        with st.container(border=True):
            st.write("Agrupa elementos visualmente, como um cartão.")
            st.button("Botão dentro do cartão", key="lay_btn_cartao")
        ver_codigo(
            """
with st.expander("Detalhes"):
    st.write("...")
with st.container(border=True):
    st.write("Um cartão")
"""
        )
    with c5:
        st.subheader("Popover")
        with st.popover(":material/tune: Abrir opções"):
            st.write("Um menu flutuante para opções secundárias.")
            st.checkbox("Mostrar valores de referência", key="lay_pop_check")
        if st.session_state.get("lay_pop_check"):
            st.caption("Valores de referência ativados no popover.")
        ver_codigo(
            """
with st.popover("Abrir opções"):
    st.checkbox("Mostrar valores de referência")
"""
        )

        st.subheader("st.empty: atualizar um mesmo lugar")
        lugar = st.empty()
        lugar.info("Este espaço será substituído.")
        if st.button("Contagem regressiva", key="lay_empty", icon=":material/timer:"):
            for n in range(3, 0, -1):
                lugar.warning(f"{n}...")
                time.sleep(0.3)
            lugar.success("Pronto! O mesmo lugar foi reescrito várias vezes.")
        ver_codigo(
            """
lugar = st.empty()
for n in range(3, 0, -1):
    lugar.warning(f"{n}...")
    time.sleep(0.3)
lugar.success("Pronto!")
"""
        )


# ---------------------------------------------------------------------------
# 7. Estado e formulários
# ---------------------------------------------------------------------------
@st.cache_data(show_spinner="Executando a consulta lenta...")
def consulta_lenta(n_linhas: int) -> pd.DataFrame:
    """Simula uma consulta demorada (1,5 s) que vale a pena guardar em cache."""
    time.sleep(1.5)
    rng = np.random.default_rng(n_linhas)
    return pd.DataFrame(
        {
            "idade": rng.integers(18, 90, n_linhas),
            "glicemia": rng.normal(105, 20, n_linhas).round(1),
        }
    )


def somar(valor: int) -> None:
    st.session_state.contador += valor


def zerar() -> None:
    st.session_state.contador = 0


def pagina_estado():
    cabecalho(
        "Estado e formulários",
        "Como lembrar valores entre execuções, agrupar entradas e evitar recomputar.",
    )

    # --- session_state e callbacks
    st.subheader("Contador com st.session_state e callbacks")
    st.write(
        "Como o script roda de novo a cada clique, uma variável comum voltaria a zero. "
        "`st.session_state` guarda valores durante a sessão."
    )
    if "contador" not in st.session_state:
        st.session_state.contador = 0
    c1, c2, c3, c4 = st.columns([1, 1, 1, 2])
    c1.button("−1", on_click=somar, args=(-1,), key="est_menos")
    c2.button("+1", on_click=somar, args=(1,), key="est_mais")
    c3.button("Zerar", on_click=zerar, key="est_zerar")
    with c4.container(border=True):
        st.metric("Contador", st.session_state.contador)
    ver_codigo(
        """
if "contador" not in st.session_state:
    st.session_state.contador = 0

def somar(valor):
    st.session_state.contador += valor

st.button("+1", on_click=somar, args=(1,))   # o callback roda antes do script
st.metric("Contador", st.session_state.contador)
"""
    )

    st.divider()

    # --- formulário
    st.subheader("Formulário (st.form)")
    st.write(
        "Dentro de um formulário, mexer nos campos **não** roda o script. "
        "Tudo é processado de uma vez ao clicar em **Enviar**. Nada é gravado."
    )
    cf1, cf2 = st.columns([3, 2])
    with cf1:
        with st.form("cadastro"):
            nome = st.text_input("Nome (fictício)", key="form_nome")
            idade = st.number_input("Idade", 0, 120, 30, key="form_idade")
            unidade = st.selectbox(
                "Unidade", ["UBS Centro", "UBS Norte", "UBS Sul"], key="form_unidade"
            )
            declarou = st.checkbox("Declaro que estes dados são fictícios", key="form_ok")
            enviado = st.form_submit_button("Enviar", icon=":material/send:")
    with cf2.container(border=True):
        st.markdown("**Resultado do envio**")
        if enviado:
            if not nome.strip():
                st.error("Preencha o nome.")
            elif not declarou:
                st.warning("Marque a declaração para continuar.")
            else:
                st.success("Cadastro processado (e descartado: nada foi gravado).")
                st.json({"nome": nome, "idade": int(idade), "unidade": unidade})
        else:
            st.caption("Aguardando o envio do formulário.")
    ver_codigo(
        """
with st.form("cadastro"):
    nome = st.text_input("Nome")
    idade = st.number_input("Idade", 0, 120, 30)
    enviado = st.form_submit_button("Enviar")
if enviado:
    st.success(f"Recebido: {nome}, {idade} anos")
"""
    )

    st.divider()

    # --- cache
    st.subheader("Cache de dados (st.cache_data)")
    st.write(
        "A função abaixo demora 1,5 s. Com `@st.cache_data`, a segunda chamada com os "
        "mesmos argumentos devolve o resultado guardado, quase instantaneamente."
    )
    if "tempos_cache" not in st.session_state:
        st.session_state.tempos_cache = []
    b1, b2 = st.columns(2)
    if b1.button("Executar a função com cache", key="cache_rodar", icon=":material/play_arrow:"):
        inicio = time.perf_counter()
        df = consulta_lenta(500)
        decorrido = time.perf_counter() - inicio
        st.session_state.tempos_cache = (st.session_state.tempos_cache + [decorrido])[-2:]
        st.session_state.cache_linhas = len(df)
    if b2.button("Limpar o cache", key="cache_limpar", icon=":material/delete:"):
        consulta_lenta.clear()
        st.session_state.tempos_cache = []
        st.toast("Cache limpo.")

    tempos = st.session_state.tempos_cache
    t1, t2 = st.columns(2)
    with t1.container(border=True):
        st.metric(
            "Chamada anterior",
            f"{numero_br(tempos[-2], 3)} s" if len(tempos) >= 2 else "—",
        )
    with t2.container(border=True):
        delta = f"{numero_br(tempos[-1] - tempos[-2], 3)} s" if len(tempos) >= 2 else None
        st.metric(
            "Última chamada",
            f"{numero_br(tempos[-1], 3)} s" if tempos else "—",
            delta,
            delta_color="inverse",
        )
    if tempos:
        st.caption(
            f"A função devolveu {st.session_state.get('cache_linhas', 0)} linhas. "
            "Clique de novo para ver o cache agir; limpe o cache para recomeçar."
        )
    ver_codigo(
        """
@st.cache_data
def consulta_lenta(n):
    time.sleep(1.5)            # simula banco ou API lenta
    return gerar_dados(n)

inicio = time.perf_counter()
df = consulta_lenta(500)       # 1ª vez: ~1,5 s; depois: milissegundos
st.write(time.perf_counter() - inicio)
consulta_lenta.clear()         # limpa o cache
"""
    )


# ---------------------------------------------------------------------------
# 8. Status e feedback
# ---------------------------------------------------------------------------
MENSAGEM_ERRO_EXEMPLO = "Exemplo didático: a idade informada (-3) não pode ser negativa."


def pagina_status():
    cabecalho("Status e feedback", "Como avisar a pessoa sobre o que está acontecendo.")

    st.subheader("Mensagens")
    c1, c2 = st.columns(2)
    with c1:
        st.success("Sucesso: exame registrado.", icon=":material/check_circle:")
        st.info("Informação: resultados em até 48 h.", icon=":material/info:")
    with c2:
        st.warning("Atenção: pressão arterial acima da faixa.", icon=":material/warning:")
        st.error("Erro: CPF fictício inválido.", icon=":material/error:")
    ver_codigo(
        """
st.success("Sucesso")
st.info("Informação")
st.warning("Atenção")
st.error("Erro")
"""
    )

    st.subheader("Exibir uma exceção (st.exception)")
    st.caption("O erro abaixo é proposital: mostra como apresentar um erro sem derrubar o app.")
    try:
        raise ValueError(MENSAGEM_ERRO_EXEMPLO)
    except ValueError as erro:
        st.exception(erro)
    ver_codigo(
        """
try:
    raise ValueError("idade não pode ser negativa")
except ValueError as erro:
    st.exception(erro)
"""
    )

    st.divider()
    c3, c4 = st.columns(2)
    with c3:
        st.subheader("Barra de progresso e spinner")
        if st.button("Processar 20 prontuários fictícios", key="st_progresso"):
            barra = st.progress(0, text="Iniciando...")
            for i in range(20):
                time.sleep(0.02)
                barra.progress((i + 1) / 20, text=f"Prontuário {i + 1} de 20")
            with st.spinner("Gerando relatório..."):
                time.sleep(0.4)
            st.success("Concluído.")
        ver_codigo(
            """
barra = st.progress(0, text="Iniciando...")
for i in range(20):
    barra.progress((i + 1) / 20, text=f"{i + 1} de 20")
with st.spinner("Gerando relatório..."):
    time.sleep(0.4)
"""
        )
    with c4:
        st.subheader("st.status: etapas de um processo")
        if st.button("Rodar pipeline fictício", key="st_status"):
            with st.status("Executando pipeline...", expanded=True) as estado:
                st.write("Carregando dados sintéticos...")
                time.sleep(0.2)
                st.write("Limpando e imputando valores ausentes...")
                time.sleep(0.2)
                st.write("Treinando modelo de exemplo...")
                time.sleep(0.2)
                estado.update(label="Pipeline concluído", state="complete", expanded=False)
        ver_codigo(
            """
with st.status("Executando pipeline...", expanded=True) as estado:
    st.write("Carregando dados...")
    st.write("Treinando modelo...")
    estado.update(label="Concluído", state="complete")
"""
        )

    st.divider()
    st.subheader("Notificações e comemorações")
    c5, c6, c7 = st.columns(3)
    if c5.button("Mostrar um toast", key="st_toast", icon=":material/notifications:"):
        st.toast("Lembrete: consulta às 14h.", icon="⏰")
    if c6.button("Soltar balões", key="st_baloes", icon=":material/celebration:"):
        st.balloons()
    if c7.button("Fazer nevar", key="st_neve", icon=":material/ac_unit:"):
        st.snow()
    ver_codigo(
        """
st.toast("Lembrete: consulta às 14h.", icon="⏰")
st.balloons()
st.snow()
"""
    )


# ---------------------------------------------------------------------------
# 9. Chat
# ---------------------------------------------------------------------------
RESPOSTAS_CHAT = [
    (("ola", "oi", "bom dia", "boa tarde", "boa noite"),
     "Olá! Pergunte sobre gráficos, tabelas, widgets, layout, estado, cache, "
     "formulários, chat ou publicação."),
    (("grafico", "plotly", "altair", "chart", "mapa"),
     "Para gráficos rápidos use `st.line_chart` ou `st.bar_chart`. Para interatividade rica, "
     "`st.plotly_chart(fig)`; para gráficos declarativos, `st.altair_chart(chart)`. "
     "Veja a página **Gráficos**."),
    (("tabela", "dataframe", "editor", "planilha"),
     "Use `st.dataframe(df)` para mostrar e `st.data_editor(df)` para editar. "
     "`column_config` formata colunas (moeda, progresso, minigráficos)."),
    (("widget", "botao", "slider", "entrada", "selectbox", "input"),
     "Cada widget devolve um valor: `idade = st.slider('Idade', 0, 110)`. "
     "A página **Entradas** mostra todos."),
    (("layout", "coluna", "aba", "sidebar", "barra lateral", "expander"),
     "Organize com `st.columns`, `st.tabs`, `st.expander`, `st.container(border=True)` "
     "e `st.sidebar`."),
    (("estado", "session", "contador", "callback"),
     "`st.session_state` guarda valores entre execuções. Callbacks (`on_click`) rodam antes do script."),
    (("cache", "lento", "desempenho", "performance"),
     "Decore funções caras com `@st.cache_data` (dados) ou `@st.cache_resource` "
     "(modelos, conexões)."),
    (("formulario", "form", "enviar"),
     "Com `st.form`, os campos só são processados ao clicar em `st.form_submit_button`."),
    (("chat", "llm", "modelo", "gpt", "claude", "gemini"),
     "Esta interface usa `st.chat_message` e `st.chat_input`. Aqui as respostas vêm de "
     "regras simples; num app real, um modelo de linguagem entraria no lugar da função de resposta."),
    (("publicar", "deploy", "hospedar", "cloud", "nuvem"),
     "Coloque o código no GitHub e publique no Streamlit Community Cloud, "
     "ou rode no navegador com o stlite."),
    (("saude", "paciente", "prontuario"),
     "Em saúde, use dados sintéticos ou anonimizados nos exemplos e siga a LGPD. "
     "Veja o **Mini painel de saúde**."),
]


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return " " + sem_acento.lower() + " "


def responder(pergunta: str) -> str:
    """Assistente de regras: procura palavras-chave (sem IA, sem rede)."""
    texto = normalizar(pergunta)
    for palavras, resposta in RESPOSTAS_CHAT:
        for p in palavras:
            # palavras curtas ("oi") só valem como palavra inteira
            alvo = f" {p} " if len(p) <= 3 else p
            if alvo in texto.replace("?", " ").replace("!", " ").replace(",", " "):
                return resposta
    return (
        "Não encontrei esse assunto nas minhas regras. Tente: gráfico, tabela, widget, "
        "layout, estado, cache, formulário, chat ou publicar."
    )


def pagina_chat():
    cabecalho("Chat", "st.chat_message + st.chat_input, com histórico em st.session_state.")

    st.warning(
        "**Sem IA de verdade aqui.** As respostas vêm de regras simples por palavra-chave, "
        "sem rede. Num app real, um modelo de linguagem (LLM) entraria na função `responder`. "
        "Cuidados nesse caso: **não envie dados de pacientes** nem informações identificáveis "
        "ao modelo; prefira dados anonimizados; verifique onde os dados são processados e "
        "guardados (LGPD); registre e revise as respostas; e deixe claro que o conteúdo foi "
        "gerado por IA e não substitui a avaliação de um profissional.",
        icon=":material/shield:",
    )

    if "mensagens" not in st.session_state:
        st.session_state.mensagens = [
            {
                "papel": "assistant",
                "texto": "Olá! Sou um assistente de regras. Pergunte sobre os recursos do Streamlit.",
            }
        ]

    pergunta = st.chat_input("Pergunte, por exemplo: como faço um gráfico?")

    c1, c2 = st.columns([4, 1])
    with c2:
        if st.button("Limpar conversa", key="chat_limpar", icon=":material/delete_sweep:"):
            st.session_state.mensagens = st.session_state.mensagens[:1]
            pergunta = None

    if pergunta:
        st.session_state.mensagens.append({"papel": "user", "texto": pergunta})
        st.session_state.mensagens.append({"papel": "assistant", "texto": responder(pergunta)})

    with c2:
        st.caption(f"{len(st.session_state.mensagens)} mensagens no histórico")
    with c1:
        for msg in st.session_state.mensagens:
            avatar = "🧑‍🏫" if msg["papel"] == "user" else "🤖"
            with st.chat_message(msg["papel"], avatar=avatar):
                st.markdown(msg["texto"])

    ver_codigo(
        """
if "mensagens" not in st.session_state:
    st.session_state.mensagens = []

if pergunta := st.chat_input("Pergunte algo"):
    st.session_state.mensagens.append({"papel": "user", "texto": pergunta})
    resposta = responder(pergunta)     # aqui entraria um LLM
    st.session_state.mensagens.append({"papel": "assistant", "texto": resposta})

for msg in st.session_state.mensagens:
    with st.chat_message(msg["papel"]):
        st.markdown(msg["texto"])
"""
    )


# ---------------------------------------------------------------------------
# 10. Mini painel de saúde
# ---------------------------------------------------------------------------
SETORES = ["Clínica geral", "Pediatria", "Enfermagem", "Odontologia", "Saúde mental"]
FAIXAS = ["0–11", "12–17", "18–39", "40–59", "60+"]
TIPOS = ["Agendado", "Demanda espontânea", "Retorno"]


@st.cache_data
def gerar_atendimentos(n: int = 6000) -> pd.DataFrame:
    """Atendimentos sintéticos de uma unidade de saúde fictícia (ano de 2026)."""
    rng = np.random.default_rng(SEMENTE)
    dias = pd.date_range("2026-01-01", "2026-12-31", freq="D")
    dias_uteis = dias[dias.dayofweek < 5]
    datas = dias_uteis[rng.integers(0, len(dias_uteis), n)]
    setor = rng.choice(SETORES, n, p=[0.38, 0.18, 0.22, 0.12, 0.10])
    faixa = np.where(
        setor == "Pediatria",
        rng.choice(FAIXAS[:2], n, p=[0.75, 0.25]),
        rng.choice(FAIXAS, n, p=[0.05, 0.07, 0.33, 0.30, 0.25]),
    )
    tipo = rng.choice(TIPOS, n, p=[0.55, 0.30, 0.15])
    espera_base = np.where(tipo == "Demanda espontânea", 45, 18)
    espera = np.clip(rng.gamma(2.0, espera_base / 2.0), 2, 240).round()
    satisfacao = np.clip(np.round(5.2 - espera / 40 + rng.normal(0, 0.6, n)), 1, 5)
    df = pd.DataFrame(
        {
            "data": datas,
            "setor": setor,
            "faixa_etaria": faixa,
            "sexo": rng.choice(["F", "M"], n, p=[0.58, 0.42]),
            "tipo": tipo,
            "espera_min": espera.astype(int),
            "satisfacao": satisfacao.astype(int),
        }
    )
    return df.sort_values("data").reset_index(drop=True)


def pagina_painel():
    cabecalho(
        "Mini painel de saúde",
        "Exemplo integrado: filtros, métricas, gráficos, tabela e download.",
    )
    st.info(
        "**Dados 100% sintéticos** de uma unidade de saúde fictícia, gerados com numpy "
        "(semente fixa). Não representam pessoas, serviços ou indicadores reais.",
        icon=":material/science:",
    )

    dados = gerar_atendimentos()
    inicio_padrao = dados["data"].min().date()
    fim_padrao = dados["data"].max().date()

    with st.sidebar:
        st.markdown("### :material/filter_alt: Filtros do painel")
        periodo = st.date_input(
            "Período", (dt.date(2026, 7, 1), fim_padrao),
            min_value=inicio_padrao, max_value=fim_padrao,
            format="DD/MM/YYYY", key="pn_periodo",
        )
        setores = st.multiselect("Setores", SETORES, default=SETORES, key="pn_setores")
        faixas = st.multiselect("Faixas etárias", FAIXAS, default=FAIXAS, key="pn_faixas")
        tipos = st.multiselect("Tipo de atendimento", TIPOS, default=TIPOS, key="pn_tipos")

    if isinstance(periodo, (tuple, list)) and len(periodo) == 2:
        ini, fim = periodo
    elif isinstance(periodo, (tuple, list)) and len(periodo) == 1:
        ini, fim = periodo[0], fim_padrao  # a pessoa ainda está escolhendo a 2ª data
    elif isinstance(periodo, dt.date):
        ini, fim = periodo, fim_padrao
    else:
        ini, fim = inicio_padrao, fim_padrao

    no_periodo = dados["data"].dt.date.between(ini, fim)
    filtro = (
        no_periodo
        & dados["setor"].isin(setores)
        & dados["faixa_etaria"].isin(faixas)
        & dados["tipo"].isin(tipos)
    )
    df = dados[filtro]

    if df.empty:
        st.warning("Nenhum atendimento com esses filtros. Amplie o período ou as seleções.")
        return

    # Comparação com a unidade inteira no mesmo período (sem os demais filtros)
    ref = dados[no_periodo]
    espera_media = df["espera_min"].mean()
    satisf_media = df["satisfacao"].mean()
    pct_espontanea = (df["tipo"] == "Demanda espontânea").mean() * 100
    m1, m2, m3, m4 = st.columns(4)
    with m1.container(border=True):
        st.metric(
            "Atendimentos", numero_br(len(df)),
            f"{numero_br(len(df) / max(len(ref), 1) * 100, 0)}% da unidade",
            delta_color="off",
        )
    with m2.container(border=True):
        st.metric(
            "Espera média", f"{numero_br(espera_media, 1)} min",
            f"{numero_br(espera_media - ref['espera_min'].mean(), 1)} min vs. unidade",
            delta_color="inverse",
        )
    with m3.container(border=True):
        st.metric(
            "Satisfação média", f"{numero_br(satisf_media, 2)} / 5",
            f"{numero_br(satisf_media - ref['satisfacao'].mean(), 2)} vs. unidade",
        )
    with m4.container(border=True):
        st.metric("Demanda espontânea", f"{numero_br(pct_espontanea, 1)}%")

    semanal = (
        df.groupby([pd.Grouper(key="data", freq="W"), "setor"])
        .size()
        .rename("atendimentos")
        .reset_index()
    )
    g1, g2 = st.columns([3, 2])
    with g1:
        fig = px.area(
            semanal, x="data", y="atendimentos", color="setor",
            title="Atendimentos por semana e setor",
            labels={"data": "Semana", "atendimentos": "Atendimentos", "setor": "Setor"},
        )
        fig.update_layout(hovermode="x unified", legend_title_text="")
        st.plotly_chart(fig)
    with g2:
        espera_setor = (
            df.groupby("setor", as_index=False)["espera_min"].mean().sort_values("espera_min")
        )
        fig2 = px.bar(
            espera_setor, x="espera_min", y="setor", orientation="h",
            color="espera_min", color_continuous_scale="Teal",
            title="Espera média por setor (min)",
            labels={"espera_min": "Minutos", "setor": ""},
        )
        fig2.update_traces(texttemplate="%{x:.0f}", textposition="outside")
        fig2.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig2)

    g3, g4 = st.columns(2)
    with g3:
        piramide = df.groupby(["faixa_etaria", "sexo"]).size().rename("n").reset_index()
        piramide["n_plot"] = np.where(piramide["sexo"] == "M", -piramide["n"], piramide["n"])
        fig3 = px.bar(
            piramide, x="n_plot", y="faixa_etaria", color="sexo", orientation="h",
            category_orders={"faixa_etaria": FAIXAS[::-1]},
            title="Pirâmide de atendimentos (M à esquerda, F à direita)",
            labels={"n_plot": "Atendimentos", "faixa_etaria": "Faixa etária", "sexo": "Sexo"},
            hover_data={"n": True, "n_plot": False},
        )
        fig3.update_layout(barmode="relative")
        st.plotly_chart(fig3)
    with g4:
        fig4 = px.box(
            df, x="tipo", y="espera_min", color="tipo",
            title="Distribuição do tempo de espera por tipo",
            labels={"tipo": "", "espera_min": "Minutos"},
        )
        fig4.update_layout(showlegend=False)
        st.plotly_chart(fig4)

    st.subheader("Registros filtrados")
    tabela = df.assign(data=df["data"].dt.strftime("%d/%m/%Y"))
    st.dataframe(
        tabela,
        hide_index=True,
        height=300,
        column_config={
            "data": "Data",
            "setor": "Setor",
            "faixa_etaria": "Faixa etária",
            "sexo": "Sexo",
            "tipo": "Tipo",
            "espera_min": st.column_config.NumberColumn("Espera (min)", format="%d"),
            "satisfacao": st.column_config.ProgressColumn(
                "Satisfação (1–5)", min_value=0, max_value=5, format="%d"
            ),
        },
    )

    csv = tabela.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig")
    st.download_button(
        "Baixar CSV filtrado",
        data=csv,
        file_name="atendimentos_sinteticos_filtrados.csv",
        mime="text/csv",
        icon=":material/download:",
        key="pn_download",
    )
    st.caption(
        f"{numero_br(len(tabela))} linhas. CSV separado por “;” e com vírgula decimal, "
        "pronto para planilhas em português."
    )

    ver_codigo(
        """
dados = gerar_atendimentos()                     # função com @st.cache_data
with st.sidebar:
    setores = st.multiselect("Setores", SETORES, default=SETORES)
df = dados[dados["setor"].isin(setores)]

st.metric("Atendimentos", len(df))
st.plotly_chart(px.area(semanal, x="data", y="atendimentos", color="setor"))
st.dataframe(df, hide_index=True)
st.download_button("Baixar CSV", df.to_csv(index=False), "dados.csv", "text/csv")
"""
    )


# ---------------------------------------------------------------------------
# Navegação (st.navigation + st.Page apontando para funções deste arquivo)
# ---------------------------------------------------------------------------
PG_INICIO = st.Page(pagina_inicio, title="Início", icon=":material/home:", url_path="inicio", default=True)
PG_TEXTO = st.Page(pagina_texto, title="Texto e mídia", icon=":material/text_fields:", url_path="texto")
PG_DADOS = st.Page(pagina_dados, title="Dados", icon=":material/table_chart:", url_path="dados")
PG_GRAFICOS = st.Page(pagina_graficos, title="Gráficos", icon=":material/bar_chart:", url_path="graficos")
PG_ENTRADAS = st.Page(pagina_entradas, title="Entradas", icon=":material/tune:", url_path="entradas")
PG_LAYOUT = st.Page(pagina_layout, title="Layout", icon=":material/dashboard:", url_path="layout")
PG_ESTADO = st.Page(pagina_estado, title="Estado e formulários", icon=":material/memory:", url_path="estado")
PG_STATUS = st.Page(pagina_status, title="Status e feedback", icon=":material/notifications:", url_path="status")
PG_CHAT = st.Page(pagina_chat, title="Chat", icon=":material/chat:", url_path="chat")
PG_PAINEL = st.Page(pagina_painel, title="Mini painel de saúde", icon=":material/monitor_heart:", url_path="painel")

navegacao = st.navigation(
    {
        "Comece aqui": [PG_INICIO],
        "Exibir": [PG_TEXTO, PG_DADOS, PG_GRAFICOS],
        "Interagir": [PG_ENTRADAS, PG_LAYOUT, PG_ESTADO, PG_STATUS, PG_CHAT],
        "Exemplo integrado": [PG_PAINEL],
    }
)

st.sidebar.caption("App de demonstração com dados sintéticos · IA e Informática em Saúde")

navegacao.run()
