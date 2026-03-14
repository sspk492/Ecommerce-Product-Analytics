import pandas as pd
import matplotlib.pyplot as plt

cohort = pd.read_csv("outputs/tables/cohort_retention.csv", index_col=0)

plt.figure(figsize=(12,6))
plt.imshow(cohort, aspect='auto')

plt.title("Cohort Retention Heatmap")
plt.xlabel("Days Since First Visit")
plt.ylabel("Cohort Date")

plt.colorbar(label="Retention Rate")

plt.tight_layout()
plt.savefig("outputs/charts/cohort_retention_heatmap.png")
plt.show()