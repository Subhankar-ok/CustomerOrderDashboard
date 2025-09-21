import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load and clean data
orders = pd.read_csv('orders.csv')
orders.drop_duplicates(inplace=True)
orders['Order Date'] = pd.to_datetime(orders['Order Date'])
orders['Total Amount'] = orders['Quantity'] * orders['Unit Price']
orders['Month'] = orders['Order Date'].dt.month

# Top customers
top_customers = orders.groupby('Customer Name')['Total Amount'].sum().sort_values(ascending=False).head(10)

# Top products
top_products = orders.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(10)

# Monthly sales trend
monthly_sales = orders.groupby('Month')['Total Amount'].sum()

# Visualizations
plt.figure(figsize=(10,5))
sns.barplot(x=top_customers.index, y=top_customers.values)
plt.xticks(rotation=45)
plt.title('Top 10 Customers')
plt.show()

plt.figure(figsize=(10,5))
sns.lineplot(x=monthly_sales.index, y=monthly_sales.values, marker='o')
plt.title('Monthly Sales Trend')
plt.show()

plt.figure(figsize=(6,6))
orders.groupby('Category')['Total Amount'].sum().plot.pie(autopct='%1.1f%%')
plt.title('Sales by Category')
plt.show()

plt.figure(figsize=(6,5))
sns.heatmap(orders.corr(), annot=True, cmap='coolwarm')
plt.show()

# Export reports
top_customers.to_csv('top_customers.csv')
top_products.to_csv('top_products.csv')
orders.to_csv('cleaned_orders.csv', index=False)
