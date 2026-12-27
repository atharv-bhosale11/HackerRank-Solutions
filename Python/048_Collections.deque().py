"""
Problem Statement
A deque (double-ended queue) is a data structure that allows elements to be added and removed from both ends.

You are given an empty deque. Your task is to perform a series of operations on it using the following four methods:
- append x – Add element x to the right end of the deque.
- appendleft x – Add element x to the left end of the deque.
- pop – Remove an element from the right end of the deque.
- popleft – Remove an element from the left end of the deque.
After performing all the operations, print the remaining elements of the deque separated by spaces.
Input Format
- The first line contains an integer N, representing the number of operations.
- The next N lines contain the operation name and, where required, an integer value.
Output Format
Print the elements remaining in the deque, separated by spaces.
Sample Input
6
append 1
append 2
append 3
appendleft 4
pop
popleft

Sample Output
1 2
"""

from collections import deque

N = int(input())

d = deque()

for i in range(N):
    command = input().split()
    if command[0] == "appendleft":
        d.appendleft(command[1])
    elif command[0] == "append":
        d.append(command[1])
    elif command[0] == "pop":
        d.pop() 
    elif command[0] == "popleft":
        d.popleft()
        
print(*d)
