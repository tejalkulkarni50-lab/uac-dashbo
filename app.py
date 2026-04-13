import streamlit as st
import pandas as pd

st.title("UAC Dashboard")

file = st.file_uploader("Upload CSV", type=["csv"])

if file:
    df = pd.read_csv(file)

    df['Date'] = pd.to_datetime(df['Date'])

    st.line_chart(df['Children in HHS Care'])

else:
    st.write("Please upload CSV")
