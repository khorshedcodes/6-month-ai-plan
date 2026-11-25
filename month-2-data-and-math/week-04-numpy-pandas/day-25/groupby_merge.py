# Day 25: Sorting, GroupBy, Aggregations, and Merging
# Write your implementation here once Stage 1 Q&A is complete.
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent

order_df = pd.read_csv(DATA_DIR/"orders.csv")
product_df = pd.read_csv(DATA_DIR/"products.csv")

left_marged = pd.merge(order_df,product_df,on="product_id",how="left")
print(left_marged.shape)
missing_product = left_marged[left_marged['product_name'].isna()]
print(missing_product)

inner_marged = pd.merge(order_df,product_df,on="product_id",how="inner")
print(inner_marged.shape)

inner_marged['revenue'] = inner_marged['quantity']* inner_marged['unit_price']

df = inner_marged.sort_values(by="revenue",ascending=False)
print(df[["order_id","product_name","region","revenue"]].head(n=3))

region_summary = df.groupby('region').agg({"revenue":"sum","quantity":"sum","order_id":"count"}).reset_index()
df = df.sort_values(by="revenue", ascending=False)
print(df)
category_summary = df.groupby('category').agg({"revenue":["sum","mean"]})
print(category_summary)