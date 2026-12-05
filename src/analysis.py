import pandas as pd

data = pd.read_csv("data/student_data.csv")

print("Student Performance Analysis")
print(data)

data["Average"] = data[
    ["Maths", "Science", "English"]
].mean(axis=1)

print("\nAverage Marks:")
print(data[["Name", "Average"]])

topper = data.loc[data["Average"].idxmax()]

print("\nTopper:", topper["Name"])
print("Average:", topper["Average"])
