"""
Problem Statement: 

Set .intersection() Operation
The students of District College have subscriptions to English and French newspapers. Some students have subscribed only to the English newspaper, some only to the French newspaper, and some have subscribed to both.

You are given two sets of student roll numbers:
- The first set contains the roll numbers of students who subscribed to the English newspaper.
- The second set contains the roll numbers of students who subscribed to the French newspaper.
Your task is to find the total number of students who have subscribed to both newspapers.
Input Format
1. The first line contains an integer n, the number of students subscribed to the English newspaper.
2. The second line contains n space-separated roll numbers.
3. The third line contains an integer m, the number of students subscribed to the French newspaper.
4. The fourth line contains m space-separated roll numbers.
Output Format
Print a single integer representing the total number of students who have subscribed to both English and French newspapers.
Sample Input
9
1 2 3 4 5 6 7 8 9
9
10 1 2 3 11 21 55 6 8

Sample Output
5
"""

n = int(input())

A = set(map(int,input().split()))

m = int(input())

B = set(map(int,input().split()))

common = A.intersection(B)
 
print(len(common))
