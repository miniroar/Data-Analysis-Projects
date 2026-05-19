import pandas as pd
import matplotlib.pyplot as plt # pyright: ignore[reportMissingModuleSource]


sales_data = {
    'Product': ['Laptop', 'Phone', 'Tablet', 'Headphones', 'Monitor'],
    'Sales': [50000, 35000, 20000, 15000, 25000],
    'Profit': [12000, 8000, 5000, 3000, 6000]
}

sales_df = pd.DataFrame(sales_data)


print("Total Sales:", sales_df['Sales'].sum())
print("Total Profit:", sales_df['Profit'].sum())


highest_sales = sales_df.loc[sales_df['Sales'].idxmax()]
print("Highest Selling Product:")
print(highest_sales)
 

plt.figure(figsize=(8,6))
plt.bar(sales_df['Product'], sales_df['Sales'])
plt.xlabel('Products')
plt.ylabel('Sales')
plt.title('E-commerce Sales Analysis')
plt.show()