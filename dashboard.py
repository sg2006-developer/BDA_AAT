import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("food_orders.csv")

print("\nTotal Orders:")
print(df["food"].value_counts())

df["food"].value_counts().plot(kind="bar")

plt.title("Most Ordered Food")
plt.xlabel("Food")
plt.ylabel("Orders")

plt.show()