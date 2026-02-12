import pandas as pd

student_data = pd.read_csv('student.csv')
filtered_student_data = student_data[
    (student_data['studytime'] >= 3)&
    (student_data['internet'] == 1)&
    (student_data['absences']<= 5)
]
filtered_student_data.to_csv("high_engagement.csv")
number_of_students = len(filtered_student_data)
if len(filtered_student_data) > 0:
    average_grade = filtered_student_data['grade'].mean()
    print(number_of_students," qualified the requirement, the avg grade is:", average_grade)
else:
    print("no student meet the requirement")
