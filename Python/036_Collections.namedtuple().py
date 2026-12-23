"""
Problem Statement
Dr. John Wesley has a spreadsheet containing a list of students' ID, MARKS, CLASS and NAME.

Your task is to help Dr. Wesley calculate the average marks of the students.
Note
1. Columns can be in any order. IDs, marks, class and name can be written in any order in the spreadsheet.
2. Column names are ID, MARKS, CLASS and NAME. (The spelling and case type of these names won't change.)
Input Format
- The first line contains an integer, N, the total number of students.
- The second line contains the names of the columns in any order.
- The next N lines contain the ID, MARKS, CLASS and NAME under their respective column names.
Constraints
As specified in the original HackerRank problem.
Output Format
Print the average marks of the list, correct to 2 decimal places.
Sample Input 0
5
ID         MARKS      NAME       CLASS
1          97         Raymond    7
2          50         Steven     4
3          91         Adrian     9
4          72         Stewart    5
5          80         Peter      6

Sample Input 1
5
MARKS      CLASS      NAME       ID
92         2          Calum      1
82         5          Scott      2
94         2          Jason      3
55         8          Glenn      4
82         2          Fergus     5

Sample Output 0
78.00

Sample Output 1
81.00

Explanation
Test Case 0:

Average marks:
\[
\frac{97+50+91+72+80}{5}=78.00
\]
Test Case 1:

Average marks:
\[
\frac{92+82+94+55+82}{5}=81.00
\]
"""

from collections import namedtuple

N = int(input())

columns = input().split()

Student = namedtuple('Student',columns)

total = 0 

for i in range(N):
    data = input().split()
    
    student = Student(*data)
    
    total = total + int(student.MARKS)
    
avg = total / N

print("%.2f"% avg)
