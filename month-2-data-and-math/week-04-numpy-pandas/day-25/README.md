# Day 25: Sorting, GroupBy, Aggregations & Merging

## Topics
- Sorting rows: `.sort_values(by=..., ascending=...)`
- Creating computed columns: `df["revenue"] = df["quantity"] * df["unit_price"]`
- Grouping & Aggregating: `.groupby(...)`, `.agg({...})`
- Joining tables: `pd.merge(left, right, on=..., how="inner" | "left")`

## Files
- `orders.csv` — Customer order transactions (`order_id`, `product_id`, `region`, `quantity`).
- `products.csv` — Product catalog (`product_id`, `product_name`, `category`, `unit_price`).
- `groupby_merge.py` — Your independent implementation script.
