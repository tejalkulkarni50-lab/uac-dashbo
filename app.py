mport streamlit as st
import pandas as pd

st.title("UAC Dashboard")

df = pd.read_csv("data.csv")

df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')

df['Total_Load'] = df['Children in CBP custody'] + df['Children in HHS Care']
df['Net_Intake'] = df['Children transferred out of CBP custody'] - df['Children discharged from HHS Care']

st.line_chart(df.set_index('Date')['Total_Load'])
st.line_chart(df.set_index('Date')['Net_Intake'])
