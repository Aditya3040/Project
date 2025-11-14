import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="🧠 Mental Health Trend Forecasting", layout="wide")

st.title("🧠 Mental Health Trend Prediction Dashboard (2015–2025)")
st.markdown("### Analyze and forecast public mental health interest using Google Trends data")

# Load data
df = pd.read_csv("mental_health_trends.csv", parse_dates=['date'])
df.set_index('date', inplace=True)
df_monthly = df.resample('M').mean()

# Sidebar
option = st.sidebar.selectbox("Choose Visualization", ["Trends", "Correlations", "Forecasts"])

if option == "Trends":
    st.subheader("📈 Monthly Mental Health Trends (2015–2025)")
    fig = px.line(df_monthly, x=df_monthly.index, y=df_monthly.columns, title="Google Trends Over Time")
    st.plotly_chart(fig, use_container_width=True)

elif option == "Correlations":
    st.subheader("🔍 Correlation Heatmap")
    st.write(df_monthly.corr())
    fig = px.imshow(df_monthly.corr(), text_auto=True, color_continuous_scale='RdBu_r')
    st.plotly_chart(fig, use_container_width=True)

elif option == "Forecasts":
    forecast_df = pd.read_csv("forecasted_trends.csv", parse_dates=['date'])
    st.subheader("📊 Forecasted Trends (Next 12 Months)")
    fig = px.line(forecast_df, x='date', y=forecast_df.columns[1:], title="LSTM Forecasted Trends")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption("Developed by: Aditya | Powered by LSTM & XGBoost Forecasting Models")
import streamlit as st
import pandas as pd
from pytrends.request import TrendReq
import matplotlib.pyplot as plt

st.title("Analyze and forecast public mental health interest using Google Trends data")

# -----------------------------
# LIVE GOOGLE TRENDS FETCH
# -----------------------------
pytrends = TrendReq(hl='en-US', tz=330)

pytrends.build_payload(
    kw_list=['mental health'],
    timeframe='today 5-y'
)

df = pytrends.interest_over_time()

if 'isPartial' in df.columns:
    df = df.drop(columns=['isPartial'])

df = df.reset_index()

st.subheader("Live data fetched from Google Trends")
st.dataframe(df)

# Plot
fig, ax = plt.subplots()
ax.plot(df['date'], df['mental health'])
plt.xticks(rotation=45)
st.pyplot(fig)


