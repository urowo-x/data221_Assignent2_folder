import pandas as pd
from numpy.ma.extras import average

student_data_for_question_5 = pd.read_csv('student.csv')

student_data_for_question_5['grade band'] = pd.cut(student_data_for_question_5['grade'],
                                                   bins = [-float('inf'),9,14,float('inf')],
                                                   labels = ['Low','Medium','High'],
                                                   right = True,
                                                   include_lowest= True)
summary_table = ['Low','Medium','High']
rows = []

for band in summary_table:
    group = student_data_for_question_5[student_data_for_question_5['grade band'] == band]
    number_of_student = len(group)
    if number_of_student == 0:
        average_absents = 0.0
        percentage_of_student_with_internet = 0.0
    else:
        average_absents = group['absences'].mean()
        percentage_of_student_with_internet = group['internet'].sum() / number_of_student * 100
    rows.append({
        'grade band': band,
        'number of students': number_of_student,
        'average absences': average_absents,
        'percentage with internet': percentage_of_student_with_internet
    })
summary = pd.DataFrame(rows)
print(summary)
summary.to_csv('student_bands.csv', index=False)