# Import libraries
import pandas as pd
from sklearn.linear_model import LogisticRegression

# Create dataset
data = {
    "Name": ["Sam", "Nidhi", "Tejas", "Ricky", "Sai"],
    "GRE": [750, 600, 700, 500, 650],
    "GPA": [3.8, 3.2, 3.6, 2.8, 3.4],
    "Rank": [1, 2, 1, 4, 3],
    "Admit": [1, 1, 1, 0, 0]
}

df = pd.DataFrame(data)

# Features and target
X = df[["GRE", "GPA", "Rank"]]
y = df["Admit"]

# Train model
model = LogisticRegression()
model.fit(X, y)

# Input new student details
name = input("Enter Student Name: ")
gre = int(input("Enter GRE Score: "))
gpa = float(input("Enter GPA: "))
rank = int(input("Enter College Rank (1-4): "))

# Create DataFrame for prediction
new_student = pd.DataFrame({
    "GRE": [gre],
    "GPA": [gpa],
    "Rank": [rank]
})

# Predict admission
result = model.predict(new_student)

# Display result
print("\nStudent Name:", name)

if result[0] == 1:
    print("Admission Status: Admitted")
else:
    print("Admission Status: Not Admitted")
