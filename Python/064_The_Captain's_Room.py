"""
Problem Statement: 

The Captain's Room
Mr. Anant Asankhya is the manager of the INFINITE hotel. The hotel has an unlimited number of rooms.
 
One day, a finite number of tourists arrive at the hotel.

The tourists consist of:
- One Captain.
- An unknown number of families, with each family containing exactly K members, where K ≠ 1.
The Captain is given a separate room, while each family shares one room.

Mr. Anant has an unordered list of room numbers for all tourists.
- Every family room number appears exactly K times.
- The Captain's room number appears only once.
Your task is to help Mr. Anant find the Captain's room number.
Input Format
1. The first line contains an integer K, representing the size of each family group.
2. The second line contains an unordered list of room numbers separated by spaces.
Constraints
As given in the original HackerRank problem.
Output Format
Print the Captain's room number.
Sample Input
5
1 2 3 6 5 4 4 2 5 3 6 1 6 5 3 2 4 1 2 5 1 4 3 6 8 4 3 1 5 6 2

Sample Output
8

Explanation
The group size is K = 5.

Every room number appears exactly 5 times except room number 8, which appears only once.

Therefore, the Captain's room number is 8.
"""

K = int(input())

rooms = list(map(int,input().split()))

unique_room = set(rooms)

result = (sum(unique_room) * K - sum(rooms)) //(K - 1)

print(result)
