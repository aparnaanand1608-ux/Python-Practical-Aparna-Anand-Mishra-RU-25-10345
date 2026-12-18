# Name: Aparna Anand Mishra
# Roll No: RU-25-10345 

import pandas as pd
from pathlib import Path

folder = Path(__file__).parent
data = [
    [1001,"2026-01-02","North","Food","Rice",5,60],
    [1002,"2026-01-03","South","Home","Mug",3,120],
    [1003,"2026-01-04","East","Food","Oil",2,150],
    [1004,"2026-01-05","West","Tech","Mouse",4,350],
    [1005,"2026-01-06","North","Food","Flour",6,45],
    [1006,"2026-01-07","South","Tech","Keyboard",2,700],
    [1007,"2026-01-08","East","Home","Plate",8,80],
    [1008,"2026-01-09","West","Food","Tea",3,200],
    [1009,"2026-01-10","North","Tech","Cable",5,90],
    [1010,"2026-01-11","South","Food","Sugar",4,50],
    [1011,"2026-01-12","East","Home","Bottle",2,250],
    [1012,"2026-01-13","West","Tech","Headphones",1,1200],
    [1013,"2026-01-14","North","Food","Salt",7,20],
    [1014,"2026-01-15","South","Home","Towel",3,180],
    [1015,"2026-01-16","East","Tech","Adapter",2,400],
    [1016,"2026-01-17","West","Food","Biscuits",10,30],
    [1017,"2026-01-18","North","Home","Basket",2,160]
]
df = pd.DataFrame(data, columns=["Order_ID","Date","Region","Category","Product","Units_Sold","Unit_Price"])
df.loc[2, "Units_Sold"] = None
df.loc[5, "Region"] = None
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # add 2 duplicate rows
df.to_csv(folder / "sales_raw.csv", index=False)

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price  # aligned Series arithmetic

print("Cleaned data:")
print(df.to_string(index=False))
print("\\nFiltered using loc (sales >= 300):")
print(df.loc[df["Total_Sales"] >= 300, ["Order_ID","Product","Total_Sales"]])
print("\\nFirst five rows using iloc:")
print(df.iloc[:5])
print("\\nGrouped by Region and Category:")
print(df.groupby(["Region","Category"])["Total_Sales"].agg(["sum","mean","count"]))
print("\\nDescription:")
print(df.describe(include="all"))
df.to_csv(folder / "sales_cleaned.csv", index=False)
print("\\nSaved sales_raw.csv and sales_cleaned.csv")
