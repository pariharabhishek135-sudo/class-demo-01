import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Page Settings
st.set_page_config(page_title="Car Sales Analysis", page_icon="🚗", layout="wide")

# Title
st.title("🚗 Car Sales Analysis Dashboard")
st.write("### Welcome to Car Sales Data Analysis")

# Load Data
df = pd.read_csv("Cars_cleaned.csv")

# Sidebar
st.sidebar.header("Filter Data")

location = st.sidebar.selectbox(
    "Select Location",
    ["All"] + list(df["Location"].unique())
)

fuel = st.sidebar.selectbox(
    "Select Fuel Type",
    ["All"] + list(df["Fuel_Type"].unique())
)

# Apply Filters
filtered_df = df.copy()

if location != "All":
    filtered_df = filtered_df[filtered_df["Location"] == location]

if fuel != "All":
    filtered_df = filtered_df[filtered_df["Fuel_Type"] == fuel]

# Dataset
st.subheader("Dataset")
st.dataframe(filtered_df)

# Dataset Information
st.subheader("Dataset Shape")
col1, col2 = st.columns(2)

col1.metric("Rows", filtered_df.shape[0])
col2.metric("Columns", filtered_df.shape[1])

# Summary
st.subheader("Statistical Summary")
st.write(filtered_df.describe())

# Fuel Type Chart
st.subheader("Fuel Type Distribution")

fuel_count = filtered_df["Fuel_Type"].value_counts()

fig, ax = plt.subplots()
fuel_count.plot(kind="bar", ax=ax)
plt.xticks(rotation=0)

st.pyplot(fig)

# Transmission Chart
st.subheader("Transmission Distribution")

trans = filtered_df["Transmission"].value_counts()

fig2, ax2 = plt.subplots()
trans.plot(kind="pie", autopct="%1.1f%%", ax=ax2)

st.pyplot(fig2)

# Footer
st.success("Project Developed using Streamlit ❤️")
