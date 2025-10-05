import pandas as pd

# Load the Excel file
df = pd.read_excel('sales_data.xlsx')

# Show the first few rows to confirm
print(df.head())
# Total sales amount
total_sales = df['Sales Amount'].sum()
print("Total Sales Amount:", total_sales)

# Total units sold by product
units_by_product = df.groupby('Product')['Units Sold'].sum()
print("Units Sold by Product:\n", units_by_product)

# Sales amount by region
sales_by_region = df.groupby('Region')['Sales Amount'].sum()
print("Sales Amount by Region:\n", sales_by_region)

# Salesperson performance (total sales amount)
sales_by_person = df.groupby('Salesperson')['Sales Amount'].sum()
print("Sales by Salesperson:\n", sales_by_person)
import matplotlib.pyplot as plt

# Plot sales by product
units_by_product.plot(kind='bar')
plt.title('Units Sold by Product')
plt.ylabel('Units Sold')
plt.show()
