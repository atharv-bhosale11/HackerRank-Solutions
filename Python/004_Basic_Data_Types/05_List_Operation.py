"""
Problem Statement
Consider an empty list (my_list = []). You can perform the following commands:
1. insert i e: Insert integer e at position i.
2. print: Print the list.
3. remove e: Delete the first occurrence of integer e.
4. append e: Insert integer e at the end of the list.
5. sort: Sort the list in ascending order.
6. pop: Remove the last element from the list.
7. reverse: Reverse the list.
Initialize your list and read an integer N, followed by N lines of commands.

Iterate through each command in order and perform the corresponding operation on your list.
"""

if __name__ == '__main__':
    N = int(input())
    
my_list = []

for i in range(N):
    command = input().split()
    
    if command[0] == 'insert':
        my_list.insert(int(command[1]),int(command[2])) 
    elif command[0] == 'print':
        print(my_list)
    elif command[0] == 'remove':
        my_list.remove(int(command[1]))
    elif command[0] == 'append':
        my_list.append(int(command[1]))
    elif command[0] == 'sort':
        my_list.sort()
    elif command[0] == 'pop':
        my_list.pop()
    elif command[0] == 'reverse':
        my_list.reverse()
        
     
