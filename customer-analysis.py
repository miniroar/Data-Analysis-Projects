import pandas as pd
import numpy as np
import matplotlib.pyplot as plt # type: ignore

np.random.seed(42)

customer_data = pd.DataFrame({
    'Customer_ID': range(1, 101),
    'Age': np.random.randint(18, 60, 100),
    'Annual_Income': np.random.randint(20000, 120000, 100),
    'Spending_Score': np.random.randint(1, 100, 100)
})

print(customer_data.head())
print(customer_data.describe())

high_spenders = customer_data[customer_data['Spending_Score'] > 70]
print("High Spending Customers:")
print(high_spenders.head())

plt.figure(figsize=(8,6))
plt.scatter(customer_data['Annual_Income'], customer_data['Spending_Score'])
plt.xlabel('Annual Income')
plt.ylabel('Spending Score')
plt.title('Customer Segmentation Analysis')
plt.show()