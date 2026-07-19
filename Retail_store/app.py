"""
Retail Store Sales - Insights Dashboard
Run with: streamlit run app.py
"""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
 
st.set_page_config(page_title="Retail Store Sales Dashboard", layout="wide")
sns.set_style("whitegrid")
 
 
@st.cache_data
def load_data():
    df = pd.read_csv("C:/Users/sahil shaikh/Desktop/Data analyst project/Retail_store/data/processed/retail_store_sales_clean.csv")
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"])
    df["Month"] = df["Transaction Date"].dt.to_period("M").astype(str)
    df["DayOfWeek"] = df["Transaction Date"].dt.day_name()
    df["Discount Applied"] = df["Discount Applied"].fillna("Unknown")
    return df
 
 
df = load_data()
 
st.title("🛒 Retail Store Sales — Insights Dashboard")
st.caption("Exploratory data analysis of 12,575 retail transactions (2022–2024)")
 
# ---------------- Sidebar filters ----------------
st.sidebar.header("Filters")
categories = st.sidebar.multiselect(
    "Category", options=sorted(df["Category"].unique()), default=None
)
locations = st.sidebar.multiselect(
    "Location", options=sorted(df["Location"].unique()), default=None
)
 
filtered = df.copy()
if categories:
    filtered = filtered[filtered["Category"].isin(categories)]
if locations:
    filtered = filtered[filtered["Location"].isin(locations)]
 
# ---------------- Top-level KPIs ----------------
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${filtered['Total Spent'].sum():,.0f}")
col2.metric("Transactions", f"{len(filtered):,}")
col3.metric("Avg Transaction Value", f"${filtered['Total Spent'].mean():,.2f}")
col4.metric("Unique Customers", f"{filtered['Customer ID'].nunique()}")
 
st.divider()
 
# ---------------- Category performance ----------------
st.subheader("Revenue by Category")
cat_rev = (
    filtered.groupby("Category")["Total Spent"].sum().sort_values(ascending=False)
)
fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(x=cat_rev.values, y=cat_rev.index, ax=ax, palette="viridis")
ax.set_xlabel("Total Spent ($)")
ax.set_ylabel("")
st.pyplot(fig)
 
top_cat, bottom_cat = cat_rev.index[0], cat_rev.index[-1]
gap_pct = (cat_rev.iloc[0] - cat_rev.iloc[-1]) / cat_rev.iloc[-1] * 100
st.markdown(
    f"**Insight:** *{top_cat}* is the top-performing category "
    f"(${cat_rev.iloc[0]:,.0f}), while *{bottom_cat}* trails "
    f"(${cat_rev.iloc[-1]:,.0f}) — a {gap_pct:.0f}% gap between best and worst category."
)
 
st.divider()
 
# ---------------- Monthly trend ----------------
st.subheader("Monthly Sales Trend")
monthly = filtered.groupby("Month")["Total Spent"].sum().sort_index()
fig, ax = plt.subplots(figsize=(10, 4))
monthly.plot(ax=ax, marker="o")
ax.set_ylabel("Total Spent ($)")
ax.set_xlabel("Month")
plt.xticks(rotation=45)
st.pyplot(fig)
 
peak_month = monthly.idxmax()
st.markdown(
    f"**Insight:** {peak_month} was the strongest month "
    f"(${monthly.max():,.0f} in sales). Check whether this repeats "
    f"across years (seasonality) or was a one-off."
)
 
st.divider()
 
# ---------------- Customers ----------------
st.subheader("Top Customers")
c1, c2 = st.columns(2)
 
cust_spend = (
    filtered.groupby("Customer ID")["Total Spent"].sum().sort_values(ascending=False)
)
cust_freq = filtered["Customer ID"].value_counts()
 
with c1:
    st.markdown("**Top 10 by Total Spend**")
    st.dataframe(cust_spend.head(10).reset_index().rename(
        columns={"index": "Customer ID", "Total Spent": "Total Spent ($)"}
    ))
 
with c2:
    st.markdown("**Top 10 by Frequency**")
    st.dataframe(cust_freq.head(10).reset_index().rename(
        columns={"index": "Customer ID", "Customer ID": "Transactions"}
    ))
 
overlap = set(cust_spend.head(5).index) & set(cust_freq.head(5).index)
if overlap:
    st.markdown(
        f"**Insight:** {', '.join(overlap)} appear in both the top spenders "
        f"and top frequency lists — these are repeat, high-value customers "
        f"worth targeting for loyalty programs, not one-time big spenders."
    )
 
st.divider()
 
# ---------------- Discount effect ----------------
st.subheader("Does Discount Usage Affect Average Spend?")
discount_effect = filtered.groupby("Discount Applied")["Total Spent"].mean()
fig, ax = plt.subplots(figsize=(6, 4))
sns.barplot(x=discount_effect.index, y=discount_effect.values, ax=ax, palette="mako")
ax.set_ylabel("Average Total Spent ($)")
st.pyplot(fig)
 
st.divider()
 
# ---------------- Online vs In-store ----------------
st.subheader("Online vs In-store")
loc_summary = filtered.groupby("Location")["Total Spent"].agg(["sum", "mean", "count"])
loc_summary.columns = ["Total Revenue", "Avg Transaction", "Transactions"]
st.dataframe(loc_summary.style.format({"Total Revenue": "${:,.0f}", "Avg Transaction": "${:,.2f}"}))
 
st.divider()
 
# ---------------- Day of week ----------------
st.subheader("Sales by Day of Week")
day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
day_sales = filtered.groupby("DayOfWeek")["Total Spent"].sum().reindex(day_order)
fig, ax = plt.subplots(figsize=(8, 4))
sns.barplot(x=day_sales.index, y=day_sales.values, ax=ax, palette="crest")
ax.set_ylabel("Total Spent ($)")
plt.xticks(rotation=45)
st.pyplot(fig)
 
st.divider()
st.caption("Data source: Kaggle — Retail Store Sales (Dirty Data for Cleaning Training)")