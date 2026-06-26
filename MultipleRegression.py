from sklearn.linear_model import LinearRegression

# Student Names
students = ["Sam", "Nidhi", "Tejas", "Ricky", "sai",
            "Kamlesh", "Vinay", "Dharmesh", "Mitu", "Roma"]

# Features: [Study Hours, Attendance]
X = [
    [3,60],
    [3,65],
    [6,85],
    [7,90],
    [5,70],
    [1,50],
    [8,95],
    [3,60],
    [6,80],
    [1,40]
]

# Final Marks
y = [80,90,45,80,55,30,20,45,30,25]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Display existing students and results
print("Student Results")
print("-" * 40)

for i in range(len(students)):
    result = "Pass" if y[i] >= 40 else "Fail"
    print(students[i], "- Marks:", y[i], "-", result)

# Predict for a new student
new_student_name = "Nidhi"
new_student = [[4,75]]

predicted_marks = model.predict(new_student)[0]

result = "Pass" if predicted_marks >= 40 else "Fail"

print("\nNew Student Prediction")
print("-" * 40)
print("Name:", new_student_name)
print("Predicted Marks:", round(predicted_marks, 2))
print("Result:", result)
