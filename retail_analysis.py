import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------
# Load Dataset
# ---------------------------

try:
    df = pd.read_csv("superstore.csv", encoding="latin1")
except:
    try:
        df = pd.read_csv("superstore.csv", encoding="cp1252")
    except:
        df = pd.read_csv("superstore.csv")

# ---------------------------
# Basic Information
# ---------------------------

print("\n===== DATASET INFORMATION =====")
print(df.info())

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== MISSING VALUES =====")
print(df.isnull().sum())

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

# ---------------------------
# Clean Data
# ---------------------------

df.drop_duplicates(inplace=True)

# Convert Order Date if available
if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        errors="coerce"
    )

# ---------------------------
# Total Sales & Profit
# ---------------------------

if "Sales" in df.columns:
    print("\nTotal Sales:", round(df["Sales"].sum(), 2))

if "Profit" in df.columns:
    print("Total Profit:", round(df["Profit"].sum(), 2))

# ---------------------------
# Sales by Category
# ---------------------------

if "Category" in df.columns and "Sales" in df.columns:

    plt.figure(figsize=(8,5))

    category_sales = df.groupby("Category")["Sales"].sum().sort_values()

    category_sales.plot(kind="bar")

    plt.title("Sales by Category")
    plt.ylabel("Sales")

    plt.tight_layout()
    plt.savefig("sales_by_category.png")
    plt.show()

# ---------------------------
# Profit by Region
# ---------------------------

if "Region" in df.columns and "Profit" in df.columns:

    plt.figure(figsize=(8,5))

    region_profit = df.groupby("Region")["Profit"].sum()

    region_profit.plot(kind="bar")

    plt.title("Profit by Region")
    plt.ylabel("Profit")

    plt.tight_layout()
    plt.savefig("profit_by_region.png")
    plt.show()

# ---------------------------
# Top 10 Products
# ---------------------------

if "Product Name" in df.columns and "Sales" in df.columns:

    plt.figure(figsize=(10,6))

    top_products = (
        df.groupby("Product Name")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    sns.barplot(
        x=top_products.values,
        y=top_products.index
    )

    plt.title("Top 10 Products by Sales")

    plt.tight_layout()
    plt.savefig("top_products.png")
    plt.show()

# ---------------------------
# Monthly Sales Trend
# ---------------------------

if "Order Date" in df.columns and "Sales" in df.columns:

    monthly_sales = (
        df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
        .sum()
    )

    monthly_sales.index = monthly_sales.index.astype(str)

    plt.figure(figsize=(12,5))

    plt.plot(
        monthly_sales.index,
        monthly_sales.values,
        marker="o"
    )

    plt.xticks(rotation=45)

    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Sales")

    plt.tight_layout()
    plt.savefig("monthly_sales_trend.png")
    plt.show()

# ---------------------------
# Correlation Heatmap
# ---------------------------

numeric_cols = df.select_dtypes(include=["int64", "float64"])

if not numeric_cols.empty:

    plt.figure(figsize=(8,6))

    sns.heatmap(
        numeric_cols.corr(),
        annot=True,
        cmap="coolwarm"
    )

    plt.title("Correlation Heatmap")

    plt.tight_layout()
    plt.savefig("correlation_heatmap.png")
    plt.show()

# ---------------------------
# Insights
# ---------------------------

print("\n===== PROJECT INSIGHTS =====")

if "Category" in df.columns and "Sales" in df.columns:
    best_category = df.groupby("Category")["Sales"].sum().idxmax()
    print("Best Selling Category:", best_category)

if "Region" in df.columns and "Profit" in df.columns:
    best_region = df.groupby("Region")["Profit"].sum().idxmax()
    print("Most Profitable Region:", best_region)

print("\nEDA Completed Successfully!")
print("Charts Saved:")
print("- sales_by_category.png")
print("- profit_by_region.png")
print("- top_products.png")
print("- monthly_sales_trend.png")
print("- correlation_heatmap.png")
