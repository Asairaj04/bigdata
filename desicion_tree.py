# Simple Decision Tree Program

from sklearn.tree import DecisionTreeClassifier
import pandas as pd

# -----------------------------
# Student Data
# -----------------------------
data = {
    'Marks': [35, 90, 40, 85, 30, 75],
    'Result': ['Fail', 'Pass', 'Fail', 'Pass', 'Fail', 'Pass']
}

# Create DataFrame
df = pd.DataFrame(data)

# Input and Output
X = df[['Marks']]
y = df['Result']

# Train Model
model = DecisionTreeClassifier()
model.fit(X, y)

# Predict New Student
new_student = pd.DataFrame({'Marks': [70]})

prediction = model.predict(new_student)

print("Prediction:", prediction[0])

# -----------------------------
# Simple Text Decision Tree
# -----------------------------
print("\nDecision Tree:\n")

print("           Marks <= 50")
print("             /      \\")
print("          True      False")
print("           /           \\")
print("    Result = Fail   Result = Pass")
