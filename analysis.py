import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Datasets
# -----------------------------
leads = pd.read_csv("archive (2)/olist_marketing_qualified_leads_dataset.csv")
deals = pd.read_csv("archive (2)/olist_closed_deals_dataset.csv")

# -----------------------------
# Merge Datasets
# -----------------------------
merged = pd.merge(leads, deals, on="mql_id", how="left")

# -----------------------------
# Conversion Rate
# -----------------------------
total_leads = len(leads)
converted_customers = deals["mql_id"].nunique()
conversion_rate = (converted_customers / total_leads) * 100

print("=" * 50)
print("MARKETING FUNNEL ANALYSIS")
print("=" * 50)
print(f"Total Leads: {total_leads}")
print(f"Converted Customers: {converted_customers}")
print(f"Conversion Rate: {conversion_rate:.2f}%")
print("=" * 50)

plt.style.use("ggplot")

# ==================================================
# CHART 1 - Lead Sources Distribution
# ==================================================
lead_sources = leads["origin"].value_counts()

plt.figure(figsize=(12, 6))

lead_sources.plot(
    kind="bar",
    color="dodgerblue",
    edgecolor="black",
    linewidth=1.2
)

plt.title("Lead Sources Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Lead Source")
plt.ylabel("Number of Leads")
plt.xticks(rotation=30, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("lead_sources.png", dpi=300)
plt.show()

# ==================================================
# CHART 2 - Top Business Segments
# ==================================================
segment_counts = deals["business_segment"].value_counts().head(10)

plt.figure(figsize=(12, 6))

segment_counts.plot(
    kind="bar",
    color="teal",
    edgecolor="black",
    linewidth=1.2
)

plt.title("Top 10 Business Segments", fontsize=16, fontweight="bold")
plt.xlabel("Business Segment")
plt.ylabel("Number of Deals")
plt.xticks(rotation=30, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("business_segments.png", dpi=300)
plt.show()

# ==================================================
# CHART 3 - Lead Type Distribution
# ==================================================
lead_type_counts = deals["lead_type"].value_counts()

plt.figure(figsize=(12, 6))

lead_type_counts.plot(
    kind="bar",
    color="crimson",
    edgecolor="black",
    linewidth=1.2
)

plt.title("Lead Type Distribution", fontsize=16, fontweight="bold")
plt.xlabel("Lead Type")
plt.ylabel("Number of Deals")
plt.xticks(rotation=30, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("lead_type_distribution.png", dpi=300)
plt.show()

# ==================================================
# CHART 4 - Revenue Analysis
# ==================================================
deals["declared_monthly_revenue"] = pd.to_numeric(
    deals["declared_monthly_revenue"],
    errors="coerce"
)

revenue_by_segment = deals.groupby(
    "business_segment"
)["declared_monthly_revenue"].sum().sort_values(
    ascending=False
).head(10)

plt.figure(figsize=(12, 6))

revenue_by_segment.plot(
    kind="bar",
    color="mediumseagreen",
    edgecolor="black",
    linewidth=1.2
)

plt.title(
    "Top Revenue Generating Business Segments",
    fontsize=16,
    fontweight="bold"
)
plt.xlabel("Business Segment")
plt.ylabel("Total Revenue")
plt.xticks(rotation=30, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.savefig("revenue_analysis.png", dpi=300)
plt.show()

print("\nCharts saved successfully!")