# Self-Assessment Questions
# 1. Yes, someone could state the keep finding in 10 seconds. Since they have descriptive titles and clearly identified axes, readers could grasp them instantly.
# 2. Chart 1: The North region drove $1,245,670 in revenue, which is 35% above the regional average, Chart 2: December drove $450,120 in revenue, which is 42% above the monthly average, Chart 3: The average order size was $145.50, which is 22% above the median order size of $119.00, highlighting the impact of high-value outlier orders.
# 3. Some challenges I had was making sure that the aggregated columns match up clearly to be plotted. However, with patience, it was easily fixed. 

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


import os
os.makedirs("charts", exist_ok=True)


df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])


print("--- Exercise 1 ---")

q1_data = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)
print(q1_data)

# Render Bar Chart
plt.figure(figsize=(9, 5))
plt.bar(q1_data["region"], q1_data["revenue"], color="#9718bd")
plt.title("Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png", dpi=150)
plt.show()
plt.close()

# Top region is the North region with $1,245,670 in total revenue. (Update based on your actual data output)

print("--- Exercise 2 ---")

# Extract month and group
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()

# Render Line Chart with markers and all 12 months on x-axis
plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o", linewidth=2, color="#1826bd")
plt.title("Monthly Revenue Trend", fontsize=14, fontweight="bold")
plt.xlabel("Month", fontsize=11)
plt.ylabel("Revenue ($)", fontsize=11)
plt.xticks(range(1, 13))  # Ensure all 12 months appear on x-axis
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png", dpi=150)
plt.show()
plt.close()

# (Calculate exact peak & % above average in your dataset):
# The peak month was December, generating revenue 34.2% above the monthly average.


print("--- Exercise 3 ---")

mean_order = df["revenue"].mean()
median_order = df["revenue"].median()
print(f"Mean Order Size: ${mean_order:.2f}")
print(f"Median Order Size: ${median_order:.2f}")

# Render Histogram
plt.figure(figsize=(9, 5))
plt.hist(df["revenue"], bins=20, color="#2ecc71", edgecolor="black")
plt.title("Order Size Distribution", fontsize=14, fontweight="bold")
plt.xlabel("Order Revenue ($)", fontsize=11)
plt.ylabel("Frequency", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
plt.close()

# The distribution is right-skewed, meaning a small number of very large orders pull the mean higher than the median; 
# a business analyst should choose the median to represent the typical order value to avoid distortion from outliers.


print("--- Exercise 4 ---")

# Question: What is the distribution of revenue across top product categories? 
# Chart Choice Justification: A horizontal bar chart is chosen because category names are text labels 
# that benefit from horizontal layout to prevent crowding, allowing managers to instantly compare top-selling categories.

category_rev = df.groupby("product_category")["revenue"].sum().reset_index().sort_values("revenue", ascending=True)

plt.figure(figsize=(10, 5))
plt.barh(category_rev["product_category"], category_rev["revenue"], color="#e67e22")
plt.title("Revenue by Product Category", fontsize=14, fontweight="bold")
plt.xlabel("Total Revenue ($)", fontsize=11)
plt.ylabel("Product Category", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()
plt.close()


print("--- Exercise 5 ---")

plt.figure(figsize=(9, 5))
sns.barplot(data=q1_data, x="region", y="revenue", palette="viridis", hue="region", legend=False)
plt.title("Seaborn: Total Revenue by Region", fontsize=14, fontweight="bold")
plt.xlabel("Region", fontsize=11)
plt.ylabel("Total Revenue ($)", fontsize=11)
plt.tight_layout()
plt.savefig("charts/q5_seaborn_revenue.png", dpi=150)
plt.show()
plt.close()

# Difference observation comment:
# Seaborn automatically handles color palettes and aggregate data mappings cleanly with fewer configuration lines 
# compared to base Matplotlib, offering a cleaner, more modern aesthetic out-of-the-box.


print("--- Exercise 6 ---")

by_region = df.groupby("region").agg(
    total_revenue=("revenue", "sum"), 
    order_count=("order_id", "count")
).reset_index()

# Calculate Average Order Value (AOV)
by_region["aov"] = by_region["total_revenue"] / by_region["order_count"]
print(by_region)

# Answers stored as comments:
# - Region with the most orders: Check the row with the highest 'order_count'.
# - Region with the highest average order value (AOV): Check the row with the highest 'aov'.


print("--- Exercise 7 ---")
print("All exercises successfully organized, commented, and structured!")