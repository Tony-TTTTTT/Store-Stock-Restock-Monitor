import pandas as pd
import datetime

df = pd.read_csv("store_inventory.csv")

print ("===總庫存件數===")
print (df['Current_Stock'].sum())

df["Stock_values"] = df["Current_Stock"] * df["Unit_Cost"]
print ("===總庫存價值===")
print (df["Stock_values"].sum())

print ("===總庫存件數===")
print (df.groupby('Category')['Current_Stock'].sum())

print ("===總庫存價值===")
df["Category_Breakdown"] = df["Current_Stock"] * df["Unit_Cost"]
print(df.groupby('Category')['Category_Breakdown'].sum())

print ("===低於最低安全庫存===")
low_stock = df[df["Current_Stock"] < df["Min_Stock"]].copy()
print (low_stock[["Product_ID", "Product_Name", "Current_Stock", "Min_Stock"]])

print ("===預估補貨總預算===")
print (((low_stock["Min_Stock"] - low_stock["Current_Stock"]) * low_stock["Unit_Cost"]).sum())

today = datetime.date.today()

#low_stock.to_csv(f"{today}_category_report.csv")
#print("\n已成功匯出報表: category_report.csv")