import pandas as pd

# Doc du lieu
df = pd.read_csv("sales.csv")

# Tinh doanh thu
df["revenue"] = df["quantity"] * df["unit_price"]

# Tao bang tong hop
pivot = pd.pivot_table(
    df,
    index="date",
    values=["quantity", "revenue"],
    aggfunc="sum"
)

# Hien thi ket qua
print(pivot)