import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Title
st.title("Data Cleaning & Reporting Automation")

# Load Dataset
df = pd.read_csv("dirty_data.csv")

# Show Original Data
st.subheader("Original Dataset")
st.write(df)

# =========================
# DATA CLEANING
# =========================

# Remove duplicates
df = df.drop_duplicates()

# Fill missing Age with average
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Fill missing Department
df["Department"] = df["Department"].fillna("Unknown")

# Fill missing Salary with average
df["Salary"] = df["Salary"].fillna(df["Salary"].mean())

# Show Cleaned Data
st.subheader("Cleaned Dataset")
st.write(df)

# =========================
# REPORTING
# =========================

st.subheader("Dataset Summary")

st.write("Total Employees:", len(df))
st.write("Average Salary:", round(df["Salary"].mean(), 2))
st.write("Average Age:", round(df["Age"].mean(), 2))

# Department Count
dept_count = df["Department"].value_counts()

st.subheader("Department Distribution")

# Chart
fig, ax = plt.subplots()

ax.bar(dept_count.index, dept_count.values)

ax.set_xlabel("Department")
ax.set_ylabel("Number of Employees")
ax.set_title("Employees by Department")

st.pyplot(fig)

# Export Cleaned Data
df.to_csv("cleaned_data.csv", index=False)

st.success("Cleaned data exported successfully as cleaned_data.csv")