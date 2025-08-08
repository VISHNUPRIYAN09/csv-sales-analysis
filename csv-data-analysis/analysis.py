import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv('sales.csv')  # Replace with your actual CSV file name

# Group by 'Product' and calculate total sales
grouped = df.groupby('Product')['Sales'].sum()

# Plot the result
grouped.plot(kind='bar', 
             title='Total Sales by Product', 
             xlabel='Product', 
             ylabel='Sales', 
             colormap='viridis')

plt.tight_layout()
plt.show()