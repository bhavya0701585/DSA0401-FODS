import numpy as np

sales = np.zeros((3, 3))

print("Enter sales prices for 3 products:")

for i in range(3):
    print("\nProduct", i + 1)
    for j in range(3):
        sales[i][j] = float(input("Enter price: "))

avg_price = np.mean(sales)

print("\nSales Data:")
print(sales)

print("\nAverage price of products:", avg_price)
