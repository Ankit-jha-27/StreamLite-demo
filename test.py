import pandas as pd

# ==============================
# Read Dataset
# ==============================
df = pd.read_csv("student.csv")

print("=" * 60)
print("STUDENT DATASET")
print("=" * 60)
print(df)

# ==============================
# First 5 Records
# ==============================
print("\nFIRST FIVE RECORDS")
print(df.head())

# ==============================
# Last 5 Records
# ==============================
print("\nLAST FIVE RECORDS")
print(df.tail())

# ==============================
# Shape
# ==============================
print("\nDATASET SHAPE")
print(df.shape)

print("\nTotal Rows :", df.shape[0])
print("Total Columns :", df.shape[1])

# ==============================
# Column Names
# ==============================
print("\nCOLUMN NAMES")
print(df.columns)

# ==============================
# Data Types
# ==============================
print("\nDATA TYPES")
print(df.dtypes)

# ==============================
# Dataset Information
# ==============================
print("\nDATASET INFO")
df.info()

# ==============================
# Summary Statistics
# ==============================
print("\nSUMMARY STATISTICS")
print(df.describe())

# ==============================
# Missing Values
# ==============================
print("\nMISSING VALUES")
print(df.isnull())

print("\nTOTAL MISSING VALUES")
print(df.isnull().sum())

# ==============================
# Department Count
# ==============================
print("\nDEPARTMENT COUNT")
print(df["Department"].value_counts())

# ==============================
# Gender Count
# ==============================
print("\nGENDER COUNT")
print(df["Gender"].value_counts())

# ==============================
# Pass / Fail Count
# ==============================
print("\nPASS / FAIL COUNT")
print(df["Final_Result"].value_counts())

# ==============================
# Average Marks
# ==============================
print("\nAVERAGE MARKS")

print("Math :", df["Math"].mean())
print("Science :", df["Science"].mean())
print("English :", df["English"].mean())

# ==============================
# Maximum Marks
# ==============================
print("\nHIGHEST MARKS")

print("Math :", df["Math"].max())
print("Science :", df["Science"].max())
print("English :", df["English"].max())

# ==============================
# Minimum Marks
# ==============================
print("\nLOWEST MARKS")

print("Math :", df["Math"].min())
print("Science :", df["Science"].min())
print("English :", df["English"].min())

# ==============================
# Students with Math > 90
# ==============================
print("\nSTUDENTS SCORING MORE THAN 90 IN MATH")

print(df[df["Math"] > 90])

# ==============================
# CSE Students
# ==============================
print("\nCSE STUDENTS")

print(df[df["Department"] == "CSE"])

# ==============================
# Failed Students
# ==============================
print("\nFAILED STUDENTS")

print(df[df["Final_Result"] == "Fail"])

# ==============================
# Sort by Math Marks
# ==============================
print("\nSORTED BY MATH MARKS")

print(df.sort_values(by="Math", ascending=False))

# ==============================
# Sort by Attendance
# ==============================
print("\nSORTED BY ATTENDANCE")

print(df.sort_values(by="Attendance", ascending=False))

# ==============================
# Create Total Column
# ==============================
df["Total"] = (
    df["Math"]
    + df["Science"]
    + df["English"]
)

# ==============================
# Create Percentage Column
# ==============================
df["Percentage"] = df["Total"] / 3

print("\nTOTAL & PERCENTAGE")

print(df)

# ==============================
# Topper
# ==============================
print("\nTOPPER")

topper = df[df["Percentage"] == df["Percentage"].max()]

print(topper)

# ==============================
# Department Wise Average
# ==============================
print("\nDEPARTMENT WISE AVERAGE")

print(
    df.groupby("Department").mean(numeric_only=True)
)

# ==============================
# Department Wise Subject Average
# ==============================
print("\nSUBJECT AVERAGE BY DEPARTMENT")

print(
    df.groupby("Department")[["Math", "Science", "English"]].mean()
)

# ==============================
# Department Wise Attendance
# ==============================
print("\nATTENDANCE BY DEPARTMENT")

print(
    df.groupby("Department")["Attendance"].mean()
)

# ==============================
# Selected Columns
# ==============================
print("\nNAME | DEPARTMENT | PERCENTAGE")

print(
    df[["Name", "Department", "Percentage"]]
)

# ==============================
# Save Updated Dataset
# ==============================
df.to_csv("student_analysis.csv", index=False)

print("\nstudent_analysis.csv created successfully.")

print("\nEDA Completed Successfully.")