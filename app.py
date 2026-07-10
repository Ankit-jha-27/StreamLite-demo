import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Student Dashboard", page_icon="🎓", layout="wide")

st.title("🎓 Student Performance Dashboard")
st.markdown("---")

df = pd.read_csv("student_analysis.csv")

st.sidebar.title("Navigation")
st.sidebar.write("Student Dashboard")

st.header("Dataset")
st.dataframe(df)

st.header("Dashboard Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Students", len(df))
col2.metric("Departments", df["Department"].nunique())
col3.metric("Average Percentage", round(df["Percentage"].mean(), 2))
col4.metric("Highest Percentage", round(df["Percentage"].max(), 2))

st.header("Summary Statistics")
st.write(df.describe())

department = st.selectbox("Select Department", ["All"] + list(df["Department"].unique()))

if department == "All":
    filtered_df = df
else:
    filtered_df = df[df["Department"] == department]

st.header("Filtered Dataset")
st.dataframe(filtered_df)

student = st.selectbox("Select Student", df["Name"])

st.header("Student Details")
st.write(df[df["Name"] == student])

avg = df[["Math", "Science", "English"]].mean()

fig, ax = plt.subplots()
ax.bar(avg.index, avg.values)
ax.set_title("Average Subject Marks")
st.pyplot(fig)

dept = df["Department"].value_counts()

fig, ax = plt.subplots()
ax.bar(dept.index, dept.values)
ax.set_title("Department Wise Students")
st.pyplot(fig)

gender = df["Gender"].value_counts()

fig, ax = plt.subplots()
ax.pie(gender.values, labels=gender.index, autopct="%1.1f%%")
ax.set_title("Gender Distribution")
st.pyplot(fig)

result = df["Final_Result"].value_counts()

fig, ax = plt.subplots()
ax.bar(result.index, result.values)
ax.set_title("Pass / Fail")
st.pyplot(fig)

fig, ax = plt.subplots()
ax.plot(df["Name"], df["Attendance"], marker="o")
plt.xticks(rotation=90)
ax.set_title("Attendance")
st.pyplot(fig)

st.header("Top 5 Students")
st.dataframe(df.sort_values(by="Percentage", ascending=False).head())

st.header("Lowest 5 Students")
st.dataframe(df.sort_values(by="Percentage").head())

csv = df.to_csv(index=False)

st.download_button(
    "Download Dataset",
    csv,
    "student_analysis.csv",
    "text/csv"
)

st.markdown("---")
st.write("Developed using Python, Pandas, Matplotlib and Streamlit")