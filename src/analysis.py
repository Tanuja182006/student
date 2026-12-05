
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load the original CSV dataset
file_path = Path(__file__).resolve().parents[1] / "student_data.csv"
df = pd.read_csv(file_path)

# Display student details
print("STUDENT DETAILS")
print(df)

# Calculate total marks
subjects = ['Maths', 'Science', 'English']
df['Total'] = df[subjects].sum(axis=1)

# Calculate average marks
df['Average'] = df[subjects].mean(axis=1)

# Calculate grades
def calculate_grade(avg):
    if avg >= 90:
        return 'A'
    elif avg >= 80:
        return 'B'
    elif avg >= 70:
        return 'C'
    elif avg >= 60:
        return 'D'
    else:
        return 'F'

df['Grade'] = df['Average'].apply(calculate_grade)

# Display final performance
print("\nSTUDENT PERFORMANCE")
print(df)

# Subject-wise average
print("\nSUBJECT-WISE AVERAGE")
print(df[subjects].mean())

# Find topper
topper = df.loc[df['Total'].idxmax()]
print("\nTOPPER:", topper['Name'])

# Find lowest performer
lowest = df.loc[df['Total'].idxmin()]
print("LOWEST PERFORMER:", lowest['Name'])

# Visualize total marks
plt.figure(figsize=(8, 5))
plt.bar(df['Name'], df['Total'])
plt.title("Student Total Marks")
plt.xlabel("Student Name")
plt.ylabel("Total Marks")
plt.show()

# Visualize subject-wise marks
df.set_index('Name')[subjects].plot(kind='bar', figsize=(8, 5))
plt.title("Subject-wise Student Performance")
plt.ylabel("Marks")
plt.xticks(rotation=0)
plt.show()

print("\nAnalysis Completed Successfully!")
