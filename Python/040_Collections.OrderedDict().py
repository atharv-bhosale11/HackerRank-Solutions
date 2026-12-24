"""
Problem Statement
An OrderedDict is a dictionary that remembers the order of the keys that were inserted first.

If a new entry overwrites an existing entry, the original insertion position is left unchanged.
Task
You are the manager of a supermarket.

You have a list of items together with their prices that consumers bought on a particular day.
 
Your task is to print each item_name and net_price in order of its first occurrence.
- item_name = Name of the item.
- net_price = Quantity of the item sold multiplied by the price of each item.
Input Format
- The first line contains the number of items, N.
- The next N lines contain the item's name and price, separated by a space.
Constraints
As specified in the original HackerRank problem.
Output Format
Print the item_name and net_price in order of their first occurrence.
Sample Input
9
BANANA FRIES 12
POTATO CHIPS 30
APPLE JUICE 10
CANDY 5
APPLE JUICE 10
CANDY 5
CANDY 5
CANDY 5
POTATO CHIPS 30

Sample Output
BANANA FRIES 12
POTATO CHIPS 60
APPLE JUICE 20
CANDY 20
"""

from collections import OrderedDict

N = int(input())    

items = OrderedDict()

for i in range(N):
    data = input().split()
    
    name = " ".join(data[:-1])
    price = int(data[-1])
    
    if name in items:
        items[name] = items[name] + price
    else:
        items[name] = price
        
for name,price in items.items():
    print(name,price)

