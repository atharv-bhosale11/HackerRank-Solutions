"""
Objective
You are given a non-empty set of integers and a number of commands.

You must perform the given commands on the set.
 
The available commands are:
- pop: Removes an arbitrary element from the set.
- remove(x): Removes element x from the set. Raises a KeyError if the element does not exist.
- discard(x): Removes element x from the set. Does nothing if the element does not exist.
After executing all commands, calculate and print the sum of the remaining elements in the set.
Input Format
1. The first line contains an integer n, representing the number of elements in the set.
2. The second line contains n space-separated integers representing the set elements.
3. The third line contains an integer N, representing the number of commands.
4. The next N lines contain commands (pop, remove x, or discard x).
Constraints
- Set elements are non-negative integers.
- Each element is less than or equal to 9.
- The initial set is non-empty.
Output Format
Print the sum of all remaining elements in the set on a single line.
Sample Input
9
1 2 3 4 5 6 7 8 9
10
pop
remove 9
discard 9
discard 8
remove 7
pop
discard 6
remove 5
pop
discard 5

Sample Output
4

Explanation
Initially:
s = {1, 2, 3, 4, 5, 6, 7, 8, 9}

After executing all the commands, the remaining set is:
s = {2, 4}

The sum is:
2 + 4 = 6
"""

n = int(input())
s = set(map(int, input().split()))

N = int(input())

for i in range(N):
    command = input().split()

    if command[0] == "pop":
        s.remove(min(s))

    elif command[0] == "remove":
        s.remove(int(command[1]))

    elif command[0] == "discard":
        s.discard(int(command[1]))

print(sum(s))
