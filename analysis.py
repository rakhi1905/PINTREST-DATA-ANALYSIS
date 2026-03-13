import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# LOAD DATASET (MOST IMPORTANT)
# -------------------------------
df = pd.read_csv("pinterest_finalised.csv")

# -------------------------------
# GRAPH 5: Top 10 Pins by Repin Count (Pie Chart)
# -------------------------------

top_titles = (
    df[['title', 'repin_count']]
    .dropna()
    .sort_values(by='repin_count', ascending=False)
    .head(10)
)

plt.figure(figsize=(8,8))
plt.pie(
    top_titles['repin_count'],
    labels=top_titles['title'],
    autopct='%1.1f%%',
    startangle=140
)
plt.title("Top 10 Pinterest Pins by Repin Count")
plt.tight_layout()
plt.savefig("graph_5_top_titles_by_repins_pie.png")
plt.close()
