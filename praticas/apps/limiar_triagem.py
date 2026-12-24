# Explorador de limiar de triagem (material didático da trilha de saúde, notebook S3).
# Para abrir no computador: streamlit run nome_deste_arquivo.py (ou no navegador, com o stlite).
# Usa o conjunto público de câncer de mama de Wisconsin, que já vem dentro do scikit-learn.
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

st.set_page_config(page_title="Explorador de limiar de triagem", layout="wide")


@st.cache_data
def treinar_modelo():
    """Treina a regressão logística com escala e devolve o alvo e as probabilidades do teste."""
    dados = load_breast_cancer()
    X = dados.data
    y = (dados.target == 0).astype(int)          # alvo invertido: 1 = maligno, 0 = benigno
    X_treino, X_teste, y_treino, y_teste = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=42)
    modelo = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    modelo.fit(X_treino, y_treino)
    return y_teste, modelo.predict_proba(X_teste)[:, 1]


def contar(y_real, prob, limiar):
    """Matriz de confusão no limiar escolhido: VP, FN, FP, VN."""
    previsto = prob >= limiar
    vp = int(np.sum(previsto & (y_real == 1)))
    fn = int(np.sum(~previsto & (y_real == 1)))
    fp = int(np.sum(previsto & (y_real == 0)))
    vn = int(np.sum(~previsto & (y_real == 0)))
    return vp, fn, fp, vn


def sens_espec(y_real, prob, limiar):
    vp, fn, fp, vn = contar(y_real, prob, limiar)
    return vp / (vp + fn), vn / (vn + fp)


def valores_preditivos(sens, espec, prev):
    """VPP e VPN pela fórmula de Bayes, para uma prevalência qualquer."""
    den_vpp = sens * prev + (1 - espec) * (1 - prev)
    den_vpn = espec * (1 - prev) + (1 - sens) * prev
    vpp = sens * prev / den_vpp if den_vpp > 0 else float("nan")
    vpn = espec * (1 - prev) / den_vpn if den_vpn > 0 else float("nan")
    return vpp, vpn


def pct(valor):
    """0.925 -> '92,5%'; valor indefinido -> 'indefinido'."""
    if np.isnan(valor):
        return "indefinido"
    return f"{valor * 100:.1f}%".replace(".", ",")


y_teste, prob_teste = treinar_modelo()
prev_teste = y_teste.mean()

st.title("Explorador de limiar de triagem")
st.write(
    "Um modelo de classificação devolve uma probabilidade, e quem decide o que é \"positivo\" é o "
    "**limiar de decisão**. Aqui, uma regressão logística treinada com o conjunto público de câncer de mama "
    "de Wisconsin estima a probabilidade de um nódulo ser maligno. Mova o limiar e veja a troca entre "
    "sensibilidade e especificidade. Mova a prevalência e veja como o valor preditivo positivo (VPP) e o "
    "negativo (VPN) mudam com a frequência da doença no lugar onde o teste seria usado."
)
st.warning("Material didático. Este explorador não é ferramenta clínica e não deve apoiar decisões sobre pacientes.")

with st.sidebar:
    st.header("Controles")
    limiar = st.slider("Limiar de decisão", min_value=0.01, max_value=0.99, value=0.50, step=0.01,
                       help="Probabilidade a partir da qual o caso é classificado como maligno.")
    prevalencia = st.slider("Prevalência da doença (%)", min_value=0.5, max_value=50.0, value=37.0, step=0.5,
                            help=f"No conjunto de teste, a prevalência é de {pct(prev_teste)}. "
                                 "Em rastreamento, ela costuma ser bem menor.")
    st.caption(f"Conjunto de teste: {len(y_teste)} amostras, {int(y_teste.sum())} malignas.")

sens, espec = sens_espec(y_teste, prob_teste, limiar)
vpp, vpn = valores_preditivos(sens, espec, prevalencia / 100)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Sensibilidade", pct(sens), help="Dos malignos, quantos o modelo encontra (no conjunto de teste).")
col2.metric("Especificidade", pct(espec), help="Dos benignos, quantos o modelo reconhece (no conjunto de teste).")
col3.metric("VPP", pct(vpp), help="Entre os positivos, quantos são malignos, na prevalência escolhida.")
col4.metric("VPN", pct(vpn), help="Entre os negativos, quantos são benignos, na prevalência escolhida.")
st.caption(f"Sensibilidade e especificidade vêm do conjunto de teste. VPP e VPN foram recalculados pela "
           f"fórmula de Bayes para a prevalência de {pct(prevalencia / 100)}.")

esquerda, direita = st.columns([1, 2])
with esquerda:
    st.subheader("Matriz de confusão (teste)")
    vp, fn, fp, vn = contar(y_teste, prob_teste, limiar)
    matriz = pd.DataFrame([[vn, fp], [fn, vp]],
                          index=["Real: benigno", "Real: maligno"],
                          columns=["Previsto: benigno", "Previsto: maligno"])
    st.table(matriz)
    st.write(f"Falsos negativos (malignos não detectados): **{fn}**. Falsos positivos (alarmes falsos): **{fp}**.")

with direita:
    grade = np.round(np.arange(0.01, 1.00, 0.01), 2)
    curvas = np.array([sens_espec(y_teste, prob_teste, l) for l in grade])
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=grade, y=curvas[:, 0], mode="lines", name="Sensibilidade",
                             line=dict(color="#C44E52", width=3)))
    fig.add_trace(go.Scatter(x=grade, y=curvas[:, 1], mode="lines", name="Especificidade",
                             line=dict(color="#4C72B0", width=3)))
    fig.add_vline(x=limiar, line_dash="dash", line_color="gray",
                  annotation_text=f"limiar {limiar:.2f}".replace(".", ","))
    fig.update_layout(title="Sensibilidade e especificidade em função do limiar", template="plotly_white",
                      height=420, separators=",.", xaxis_title="Limiar de decisão",
                      yaxis_title="Proporção", yaxis_range=[0, 1.05], legend_title_text="",
                      margin=dict(t=50, l=10, r=10, b=10))
    st.plotly_chart(fig)

st.caption("Dados: Breast Cancer Wisconsin (Diagnostic), embutido no scikit-learn. Um único centro, "
           "amostras de punção de nódulos, sem validação externa.")
