import pandas as pd

# Load the dataset
data = pd.read_csv("../data/student_data.csv")

# Display student information
print("Student Performance Analysis")
print(data)

# Calculate average marks
data["Average"] = data[
    ["Maths", "Science", "English"]
].mean(axis=1)

# Display average marks
print("\nAverage Marks:")
print(data[["Name", "Average"]])

# Find the topper
topper = data.loc[data["Average"].idxmax()]

print("\nTopper:", topper["Name"])
print("Average:", topper["Average"])
