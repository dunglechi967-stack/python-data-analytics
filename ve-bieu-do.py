import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Doc du lieu
df = pd.read_csv("sales.csv", parse_dates=["date"])

# Tinh doanh thu
df["revenue"] = df["quantity"] * df["unit_price"]

# 1. Ve bieu do cot bang Matplotlib
plt.figure(figsize=(8, 5))
plt.bar(df["date"].dt.strftime("%Y-%m-%d"), df["revenue"])
plt.title("Doanh thu theo ngay")
plt.xlabel("Ngay")
plt.ylabel("Doanh thu")
plt.show()

# 2. Ve bieu do duong bang Seaborn
plt.figure(figsize=(8, 5))
sns.lineplot(data=df, x="date", y="revenue", marker="o")
plt.title("Xu huong doanh thu")
plt.xlabel("Ngay")
plt.ylabel("Doanh thu")
plt.show()