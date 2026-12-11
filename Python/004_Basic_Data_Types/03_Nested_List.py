"""
Problem Statement
Given the names and grades for each student in a class of N students, store them in a nested list and print the name(s) of any student(s) having the second lowest grade.

Note: If there are multiple students with the second lowest grade, order their names alphabetically and print each name on a new line.
"""


if __name__ == '__main__':
    records = []

    for i in range(int(input())):
        name = input()
        score = float(input())
        
        records.append([name,score])
        
grades = []

for record in records:
    grades.append(record[1])
    
unique = []
unique = list(set(grades))
unique.sort()

names = []

for record in records:
    if(record[1] == unique[1]):
        names.append(record[0])

names.sort()

for name in names:
    print(name)


