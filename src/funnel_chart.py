import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("outputs/tables/funnel_metrics.csv")

funnel = df[df["metric"].isin(["views","carts","purchases"])]

plt.figure(figsize=(7,5))
plt.bar(funnel["metric"], funnel["value"])

plt.title("E-commerce Conversion Funnel")
plt.xlabel("Funnel Stage")
plt.ylabel("Number of Events")

plt.tight_layout()
plt.savefig("outputs/charts/conversion_funnel.png")
plt.show()