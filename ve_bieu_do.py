import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("sales.csv")
df["revenue"] = df["quantity"] * df["unit_price"]

fig, ax = plt.subplots(2, 2, figsize=(10, 8))

# 1. Biểu đồ tròn
ax[0, 0].pie(df["revenue"], labels=df["date"], autopct="%1.1f%%")
ax[0, 0].set_title("Ty le doanh thu")

# 2. Biểu đồ phân tán
sns.scatterplot(data=df, x="quantity", y="revenue", ax=ax[0, 1])
ax[0, 1].set_title("So luong va doanh thu")

# 3. Histogram
sns.histplot(data=df, x="revenue", bins=5, ax=ax[1, 0])
ax[1, 0].set_title("Phan bo doanh thu")

# 4. Box plot
sns.boxplot(data=df, y="revenue", ax=ax[1, 1])
ax[1, 1].set_title("Do phan tan doanh thu")

plt.tight_layout()
plt.show()