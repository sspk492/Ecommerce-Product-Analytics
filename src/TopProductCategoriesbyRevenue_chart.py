import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/tables/category_summary.csv")

top_categories = df.head(10)

plt.figure(figsize=(10,6))
plt.barh(top_categories["category_code"], top_categories["revenue"])

plt.title("Top 10 Product Categories by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Category")

plt.tight_layout()
plt.savefig("outputs/charts/top_categories_revenue.png")
plt.show()