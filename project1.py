import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("car_sales_data.csv")  
print(df.head())
prices = df['Price']
mileages = df['Mileage']
avg_price = np.mean(prices)
avg_mileage = np.mean(mileages)
max_price = np.max(prices)
min_price = np.min(prices)
print("Avg Price:", avg_price)
print("Avg Mileage:", avg_mileage)
print("Max Price:", max_price)
print("Min Price:", min_price)
plt.hist(prices, color='skyblue')
plt.title("Distribution of Car Prices")
plt.xlabel("Price")
plt.ylabel("Number of Cars")
plt.show()
plt.scatter(mileages, prices, color='green')
plt.title("Mileage vs Price")
plt.xlabel("Mileage")
plt.ylabel("Price")
plt.show()
manufacturer_counts = df['Manufacturer'].value_counts()
plt.bar(manufacturer_counts.index, manufacturer_counts.values, color='orange')
plt.title("Number of Cars by Manufacturer")
plt.show()
cheap_cars = df[df['Price'] < 5000]
print(cheap_cars.head())
toyota_cars = df[df['Manufacturer'] == 'Toyota']
print(toyota_cars.head())
pivot_avg_price = pd.pivot_table(df, values='Price', index='Manufacturer', aggfunc=np.mean)
print("Pivot Table: Average Price by Manufacturer")
print(pivot_avg_price)
pivot_count = pd.pivot_table(df, values='Model', index='Manufacturer', aggfunc='count')
print("Pivot Table: Count of Cars by Manufacturer")
print(pivot_count)
pivot_count.plot(kind='bar',color='purple')
plt.title("Number of Cars by Manufacturer")
plt.ylabel("Count of Cars")
plt.show()








