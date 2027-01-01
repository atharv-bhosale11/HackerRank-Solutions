"""
Problem Statement: 
Set Mutations
We have learned about set operations such as union, intersection, difference, and symmetric difference. These operations return a new set without modifying the original set.

Python also provides the following operations to modify an existing set:
1. update()
Adds elements from another iterable or set.
2. intersection_update()
Keeps only the elements that are common to both sets.
3. difference_update() 
Removes elements found in another iterable or set.
4. symmetric_difference_update()
Keeps elements that exist in either set, but not in both.
Task
You are given a set A and N other sets.

You need to perform the specified mutation operations on set A using the other sets.

After performing all operations, calculate and print the sum of all elements in set A.
Input Format
1. The first line contains the number of elements in set A.
2. The second line contains the space-separated elements of set A.
3. The third line contains an integer N, representing the number of other sets.
4. The next N operations each contain two lines:
   - The first line contains the operation name and the number of elements in the other set.
   - The second line contains the space-separated elements of that set.
Constraints
As given in the original HackerRank problem.
Output Format
Print the sum of all elements in set A after performing all the mutation operations.
Sample Input
16
1 2 3 4 5 6 7 8 9 10 11 12 13 14 24 52
4
intersection_update 10
2 3 5 6 8 9 1 4 7 11
update 2
55 66
symmetric_difference_update 5
22 7 35 62 58
difference_update 7
11 22 35 55 58 62 66
Sample Output
38
"""

n = int(input())

A = set(map(int,input().split()))

N = int(input())

for i in range(N):
    operation , length = input().split()
    B = set(map(int,input().split()))
    
    if operation == "update":
        A.update(B)
    elif operation == "intersection_update":
        A.intersection_update(B)
    elif operation == "difference_update":
        A.difference_update(B)
    elif operation == "symmetric_difference_update":
        A.symmetric_difference_update(B)

print(sum(A))
    
    
