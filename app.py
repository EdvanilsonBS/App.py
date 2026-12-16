import pandas as pd
import streamlit as st

@st.cache_data
def carregar():
    return pd.read_csv("dados.csv")

st.title("Salários dos servidores do Ceará")

ano = st.sidebar.slider("Ano", 2020, 2023, 2023)
mes = st.sidebar.selectbox("Mês", list(range(1, 13)))
dados = carregar()
df = dados[(dados["ano"] == ano) & (dados["mes"] == mes)]

if df.empty:
    st.warning("Sem dados para esse mês.")
    st.stop()

col1, col2 = st.columns(2)
col1.metric("Servidores na página", len(df))
col2.metric("Média de proventos", f"R$ {df['total_proventos'].mean():,.2f}")

top5 = df.groupby("dsc_cargo")["total_proventos"].sum().nlargest(5)
st.subheader("Top 5 cargos por total de proventos")
st.bar_chart(top5)

with st.expander("ver os dados da pagina"):
    st.dataframe(df)