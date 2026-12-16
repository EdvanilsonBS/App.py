import pandas as pd
import requests
import streamlit as st
 
URL = ("https://api-dados-abertos.cearatransparente.ce.gov.br"
       "/transparencia/servidores/salarios")
 
@st.cache_data
def carregar(ano, mes):
    params = {"year": ano, "month": mes, "page": 1}
    resp = requests.get(URL, params=params, timeout=30)
    resp.raise_for_status()
    df = pd.DataFrame(resp.json()["data"])
    df["total_proventos"] = pd.to_numeric(df["total_proventos"])
    return df

st.title("Salários dos servidores do Ceará")
 
ano = st.sidebar.slider("Ano", 2020, 2023, 2023)
mes = st.sidebar.selectbox("Mês", list(range(1, 13)))
df = carregar(ano, mes)
 
col1, col2 = st.columns(2)
col1.metric("Servidores na página", len(df))
col2.metric("Média de proventos", f"R$ {df['total_proventos'].mean():,.2f}")
 
top5 = df.groupby("dsc_cargo")["total_proventos"].sum().nlargest(5)
st.subheader("Top 5 cargos por total de proventos")
st.bar_chart(top5)

#Tabela completa da pagina
with st.expander("ver os dados da pagina"):
    st.dataframe(df)