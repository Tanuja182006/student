import pandas as pd

# Create student dataset
data = {
    "Student_ID": [1, 2, 3, 4, 5],
    "Name": ["Rahul", "Anu", "Kiran", "Priya", "Arun"],
    "Maths": [85, 92, 65, 78, 55],
    "Science": [90, 88, 70, 85, 60],
    "English": [78, 95, 72, 89, 65]
}

df = pd.DataFrame(data)

print("Student Performance Analysis")
display(df)

# Calculate average marks
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print("Average Marks:")
display(df[["Name", "Average"]])

# Find topper
topper = df.loc[df["Average"].idxmax()]

print("Topper:", topper["Name"])
print("Highest Average:", topper["Average"])
