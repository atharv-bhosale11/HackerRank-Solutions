"""
Problem Statement
The students of District College subscribe to English and French newspapers.

Some students subscribe only to the English newspaper, some subscribe only to the French newspaper, and some subscribe to both.

You are given two sets of student roll numbers:
- One set contains the roll numbers of students subscribed to the English newspaper.
- The other set contains the roll numbers of students subscribed to the French newspaper.
Your task is to find the total number of students who have subscribed to at least one newspaper.

Students who have subscribed to both newspapers must be counted only once.
Input Format
1. The first line contains an integer n, representing the number of students subscribed to the English newspaper.
2. The second line contains n space-separated roll numbers of those students.
3. The third line contains an integer m, representing the number of students subscribed to the French newspaper.
4. The fourth line contains m space-separated roll numbers of those students.
Constraints
- 0 < n < 1000
- 0 < m < 1000
- Roll numbers are positive integers.
Output Format
Print a single integer representing the total number of students who have subscribed to at least one newspaper.
Sample Input
9
1 2 3 4 5 6 7 8 9
9
10 1 2 3 11 21 55 6 8

Sample Output
13
"""

A = int(input())

unionA = set(map(int,input().split()))

B = int(input())

unionB = set(map(int,input().split()))

print(len(unionA.union(unionB)))
