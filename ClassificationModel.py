from sklearn.tree import DecisionTreeClassifier

# Student Names
students = ["Sam", "Nidhi", "Tejas", "Ricky", "Sai",
            "Kamlii", "vinay", "Dharmesh", "Mitu", "Roma"]

# Features: [Marks, Attendance]
X = [[35,60],[40,65],[75,85],[80,90],[55,70],
     [30,50],[90,95],[45,60],[70,80],[25,40]]

# Target
y = ["Fail","Fail","Pass","Pass","Pass",
     "Fail","Pass","Fail","Pass","Fail"]

# Train Classifier
dt = DecisionTreeClassifier()
dt.fit(X, y)

# Predict result for a new student
student_name = "Sam"
new_student = [[75, 80]]   # Marks, Attendance

result = dt.predict(new_student)

print("Student Name :", student_name)
print("Marks        :", new_student[0][0])
print("Attendance   :", new_student[0][1], "%")
print("Prediction   :", result[0])
