import pandas as pd

students = {

    "Student_ID":[
        101,102,103,104,105,
        106,107,108,109,110,
        111,112,113,114,115,
        116,117,118,119,120
    ],

    "Name":[
        "Rahul","Priya","Amit","Anjali","Rohit",
        "Sneha","Karan","Riya","Arjun","Pooja",
        "Sumit","Tina","Vikash","Neha","Deep",
        "Payel","Sayan","Nikita","Abhishek","Rimpa"
    ],

    "Gender":[
        "Male","Female","Male","Female","Male",
        "Female","Male","Female","Male","Female",
        "Male","Female","Male","Female","Male",
        "Female","Male","Female","Male","Female"
    ],

    "Age":[
        20,21,22,20,23,
        21,22,20,21,22,
        20,21,22,20,23,
        22,21,20,22,21
    ],

    "Department":[
        "CSE","CSE","IT","ECE","ME",
        "CSE","IT","ECE","ME","CSE",
        "CSE","IT","ECE","ME","CSE",
        "IT","ECE","CSE","ME","IT"
    ],

    "Math":[
        78,95,67,88,56,
        92,45,85,60,99,
        74,91,66,87,54,
        93,82,96,58,89
    ],

    "Science":[
        81,91,71,84,63,
        95,50,82,55,98,
        76,89,61,90,57,
        95,84,92,62,87
    ],

    "English":[
        69,94,70,90,58,
        89,48,80,59,100,
        72,90,68,85,60,
        91,80,94,55,91
    ],

    "Attendance":[
        90,98,82,95,75,
        99,65,91,78,100,
        88,97,80,92,70,
        98,89,99,77,94
    ],

    "Final_Result":[
        "Pass","Pass","Pass","Pass","Pass",
        "Pass","Fail","Pass","Pass","Pass",
        "Pass","Pass","Pass","Pass","Pass",
        "Pass","Pass","Pass","Pass","Pass"
    ]

}

df = pd.DataFrame(students)

print(df)

df.to_csv("student.csv", index=False)

print("\nDataset created successfully.")
print("CSV file saved as student.csv")