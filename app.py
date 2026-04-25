import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="RevenueGuard", layout="wide")

# Load Data
df = pd.read_csv("processed_data.csv")
feature_importance = pd.read_csv("feature_importance.csv")

st.title("📊 RevenueGuard: Customer Churn & Revenue Risk Intelligence System")

# ================= Sidebar Controls =================
st.sidebar.header("Dashboard Controls")

# Risk Threshold Slider
risk_threshold = st.sidebar.slider(
    "Select Churn Probability Threshold",
    min_value=0.0,
    max_value=1.0,
    value=0.6,
    step=0.05
)

# Filter by Risk Level
selected_risk = st.sidebar.multiselect(
    "Filter by Risk Level",
    options=df["Risk_Level"].unique(),
    default=df["Risk_Level"].unique()
)

# Apply Filters
filtered_df = df[
    (df["Churn_Probability"] >= risk_threshold) &
    (df["Risk_Level"].isin(selected_risk))
]

# ================= KPIs =================
st.subheader("Executive Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", len(filtered_df))
col2.metric(
    "Total Revenue At Risk",
    "${:,.2f}".format(filtered_df["Revenue_At_Risk"].sum())
)
col3.metric(
    "High Risk Customers",
    len(filtered_df[filtered_df["Risk_Level"] == "High Risk"])
)

# ================= Risk Distribution =================
st.subheader("Risk Distribution")
st.bar_chart(filtered_df["Risk_Level"].value_counts())

# ================= Customer Search =================
st.subheader("Search Customer by Index")

customer_index = st.number_input(
    "Enter Customer Index (Row Number)",
    min_value=0,
    max_value=len(df)-1,
    step=1
)

if st.button("Show Customer Details"):
    st.write(df.loc[customer_index])

# ================= Top Risk Customers =================
st.subheader("Top 10 Revenue Risk Customers")

top_risk = filtered_df.sort_values(
    "Revenue_At_Risk",
    ascending=False
).head(10)

st.dataframe(top_risk[[
    "MonthlyCharges",
    "Churn_Probability",
    "Revenue_At_Risk",
    "Risk_Level"
]])

# ================= Feature Importance =================
st.subheader("Top 10 Important Features")

fig, ax = plt.subplots()
ax.barh(feature_importance["Feature"][:10],
        feature_importance["Importance"][:10])
ax.invert_yaxis()
st.pyplot(fig)

# ================= Business Insights =================
st.subheader("Key Business Insights")

st.write(f"• {len(filtered_df[filtered_df['Risk_Level']=='High Risk'])} customers exceed the selected risk threshold.")
st.write(f"• Estimated revenue exposure: ${filtered_df['Revenue_At_Risk'].sum():,.2f}.")
st.write("• Lower tenure and higher monthly charges are major churn drivers.")