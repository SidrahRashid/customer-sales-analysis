# Week 5: Advanced Data Manipulation with Pandas
# Project: Customer Sales Analysis (Final + Pivot Table)

import pandas as pd
import matplotlib.pyplot as plt
import os

try:
   
    sales_df = pd.read_csv("sales_data.csv")
    customer_df = pd.read_csv("customer_data.csv")

   
    sales_df.columns = sales_df.columns.str.strip().str.lower()
    customer_df.columns = customer_df.columns.str.strip().str.lower()

    print("Sales columns:", sales_df.columns)
    print("Customer columns:", customer_df.columns)

    sales_df["date"] = pd.to_datetime(sales_df["date"])
    sales_df["year"] = sales_df["date"].dt.year
    sales_df["month"] = sales_df["date"].dt.month_name()

   
    sales_df.drop_duplicates(inplace=True)
    customer_df.drop_duplicates(inplace=True)

    merged_df = pd.merge(
        sales_df,
        customer_df,
        left_on="customer_id",
        right_on="customerid",
        how="inner"
    )

    print("\nMerge rows:", merged_df.shape[0])

    total_revenue = sales_df["total_sales"].sum()
    avg_order_value = sales_df["total_sales"].mean()

    product_sales = sales_df.groupby("product")["total_sales"].sum()
    monthly_sales = sales_df.groupby("month")["total_sales"].sum()
    region_sales = sales_df.groupby("region")["total_sales"].sum()

    sales_pivot = pd.pivot_table(
        sales_df,
        values="total_sales",
        index="region",
        columns="product",
        aggfunc="sum",
        fill_value=0
    )

    print("\n📊 SALES PIVOT TABLE (Region x Product)")
    print(sales_pivot)

    plt.figure(figsize=(8, 6))
    sales_pivot.plot(kind="bar", stacked=True)
    plt.title("Product-wise Sales Distribution by Region")
    plt.xlabel("Region")
    plt.ylabel("Total Sales")
    plt.legend(title="Product")
    plt.tight_layout()
    plt.savefig("visualizations/pivot_sales_by_region.png")
    plt.close()


    os.makedirs("visualizations", exist_ok=True)

    # Bar Chart – Sales by Region
    plt.figure()
    region_sales.plot(kind="bar")
    plt.title("Sales by Region")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("visualizations/sales_by_region.png")
    plt.close()

    # Line Chart – Monthly Sales Trend
    plt.figure()
    monthly_sales.plot(kind="line", marker="o")
    plt.title("Monthly Sales Trend")
    plt.ylabel("Total Sales")
    plt.tight_layout()
    plt.savefig("visualizations/monthly_sales_trend.png")
    plt.close()

    print("\nCUSTOMER SALES ANALYSIS REPORT")
    print("--------------------------------")
    print(f"Total Revenue: ₹{total_revenue:,.2f}")
    print(f"Average Order Value: ₹{avg_order_value:,.2f}")
    print(f"Top Product: {product_sales.idxmax()}")
    print(f"Best Region: {region_sales.idxmax()}")

    if merged_df.empty:
        print("\n Customer-level analysis skipped.")
        print("Reason: No matching Customer IDs between datasets.")
    else:
        top_customer = (
            merged_df.groupby("customerid")["total_sales"]
            .sum()
            .idxmax()
        )
        print(f"Top Customer ID: {top_customer}")

    print("\n Analysis completed successfully.")
    print("📁 Charts saved in 'visualizations/'")

except Exception as e:
    print(" Error occurred:", e)
