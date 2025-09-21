import streamlit as st
import pandas as pd

# Load data
orders = pd.read_csv('orders.csv')
orders['Order Date'] = pd.to_datetime(orders['Order Date'])
orders['Total Amount'] = orders['Quantity'] * orders['Unit Price']
orders['Month'] = orders['Order Date'].dt.month

st.title("Customer Order Analysis Dashboard")

# Filter by month
selected_month = st.slider("Select Month", 1, 12)
filtered = orders[orders['Month'] == selected_month]

st.subheader(f"Sales in Month {selected_month}")
st.bar_chart(filtered.groupby('Product')['Quantity'].sum())

st.subheader("Top Customers")
st.dataframe(filtered.groupby('Customer Name')['Total Amount'].sum().sort_values(ascending=False))
