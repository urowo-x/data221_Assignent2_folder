# Data 221 Assignment 2

Jerry Xu 

UCID:30245408

### Question 1

[Question 1 file](data221_assignment2_question1.py)

- open the txt file: split,lower case and save the file into a function
- creat an empty list for words after clear the punctuation
- define a function to check words in the file if they got a punctuation and remove it
- check its length
- return into the clear list
- define a function to find the most common word use in the txt file
- import counter from collections
- print the output

### Question 2

[Question 2 file](data221_assignment2_question2.py)


- open the txt file: split,lower case and save the file into a function
- creat an empty list for words after clear the punctuation
- define a function to check words in the file if they got a punctuation and remove it
- check its length
- return into the clear list
- define a function that combine words in a list with a formula (x[i-1] + " " + x[i]) into a list
- import counter from collections and print the output

### Question 3

[Question 3 file](data221_assignment2_question3.py)

- import string and defaultdict
- lower case and remove gaps on file
- transfer the puncuation into space and split them for easier count
- print result

### Question 4

[Question 4 file](data221_assignment2_question4.py)

- import pandas
- read student csv file and filter the data that qualify(use & instead of ,)
- save it in another csv file
- check the number of student by len()
- calculate the avg if number of student is greater then 0

### Question 5

[Question 5 file](data221_assignment2_question5.py)

- import pandas
- read student.csv file
- use pd.cut to seperate the data into 3 sets "low,medium,high" and create a list call it summary table and an empty row list
- use for loop to do calculations on each catigory in the list and add data into the empty row list
- print and to_csv the table

### Question 6

[Question 6 file](data221_assignment2_question6.py)

- import pandas
- load data from file
- seperate crime rate data base on if the value is greater or lower then 0.5
- calculate unemployed crime data by combining unemployed rate and crime rate
- print results

### issue with question 7,8,9

- unable to connect to wiki and get data

### Question 10

[Question 10 file](data221_assignment2_question10.py)

- define a function that finds keyword by lower what user want to find and the text for a match
- use encoding utf-8
- if find matching result add into the empty list 
- print the results