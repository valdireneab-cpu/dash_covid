import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title='DashCovid', layout='wide')

st.title('DASHCOVID - Ano 2020')

pd.read_csv('/content/WHO_time_series.csv')

df.head()

df['Date_reported'] = pd.to_datetime(df['Date_reported'])

fig1 = px.line(df, x = 'Date_reported', y = 'Cumulative_cases',
               color = 'Country', title = 'Dados de Covid-19 no mundo - OMS')
fig1.update_layout(xaxis_title='Data', yaxis_title='Número de Casos Acumulados',
                   title_font_size=30)
fig1.show()

st.plotly_chart(fig1, use_container_width=True)
