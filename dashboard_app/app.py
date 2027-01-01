import pandas as pd, streamlit as st
st.title("Blue Dart Express Shipment ETL and Delivery SLA Analysis")
df = pd.read_csv("data/bluedart_express_etl_docker_cleaned.csv")
st.metric("Total value", f"{df['shipment_revenue_inr'].sum():,.0f}")
st.bar_chart(df.groupby("service_type")["shipment_revenue_inr"].sum())
st.dataframe(df.head(50))
