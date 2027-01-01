"""
Problem Statement: 
Set .symmetric_difference() Operation
Students of District College have subscriptions to English and French newspapers.

Some students subscribe only to the English newspaper, some subscribe only to the French newspaper, and some subscribe to both newspapers.

You are given two sets of student roll numbers:
- One set contains the roll numbers of students subscribed to the English newspaper.
- The other set contains the roll numbers of students subscribed to the French newspaper.
Your task is to find the total number of students who have subscribed to either the English or the French newspaper, but not both.
Input Format
1. The first line contains the number of students subscribed to the English newspaper.
2. The second line contains the space-separated roll numbers of those students.
3. The third line contains the number of students subscribed to the French newspaper.
4. The fourth line contains the space-separated roll numbers of those students.
Constraints
As given in the original HackerRank problem.
Output Format
Print the total number of students who have subscribed to the English or French newspaper, but not both.
Sample Input
9
1 2 3 4 5 6 7 8 9
9
10 1 2 3 11 21 55 6 8

Sample Output
8

Explanation
The students subscribed to only one newspaper (English or French) have these roll numbers:
4, 5, 7, 9, 10, 11, 21, 55
"""

n = int(input())
english = set(map(int,input().split()))

m = int(input())
french = set(map(int,input().split()))

result = english.symmetric_difference(french)
 
print(len(result))
