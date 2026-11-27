import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="DashCovid", layout="wide")

pd.read_csv('/content/WHO_time_series.csv')

st.title('DashCovid')
