from sklearn.svm import SVC


x = [[80,20],[65,25],[40,60],[65,45],[85,95]]
y = ["Pass","Fail","Pass","Fail","Pass"]


model = SVC()
model.fit(x, y)


Name = input("Enter your Name: ")
Marks = int(input("Enter your Marks: "))
Attendance = int(input("Enter your Attendance: "))


result = model.predict([[Marks, Attendance]])

print("Name:", Name)
print("Result:", result[0])
