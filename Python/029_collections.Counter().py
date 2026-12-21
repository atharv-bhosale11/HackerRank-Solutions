"""
Problem Statement
Raghu is a shoe shop owner. His shop has X number of shoes.

He has a list containing the sizes of all the shoes available in his shop.

There are N customers who are willing to pay a certain amount of money (xᵢ) only if they get a shoe of their desired size.

Your task is to calculate the total amount of money Raghu earns from selling shoes to these customers.
Input Format
1. The first line contains an integer X, representing the total number of shoes.
2. The second line contains X space-separated integers representing the shoe sizes available in the shop.
3. The third line contains an integer N, representing the number of customers.
4. The next N lines contain two space-separated integers:
   - The first integer represents the shoe size desired by the customer.
   - The second integer represents the price the customer is willing to pay.
Constraints
The original problem's constraints are not visible in the provided screenshot.
Output Format
Print a single integer representing the total money earned by Raghu.
Sample Input
10
2 3 4 5 6 8 7 6 5 18
6
6 55
6 45
6 55
4 40
18 60
10 50

Sample Output
200

Explanation
- Customer 1 purchases shoe size 6 for $55.
- Customer 2 purchases shoe size 6 for $45.
- Customer 3 cannot purchase size 6 because it is no longer available.
- Customer 4 purchases shoe size 4 for $40.
- Customer 5 purchases shoe size 18 for $60.
- Customer 6 cannot purchase size 10 because it is unavailable.
Total money earned = 55 + 45 + 40 + 60 = $200.
"""

from collections import Counter 

x = int(input())

shoes = list(map(int,input().split())) 

count = Counter(shoes)

N= int(input())

total = 0

for i in range(N):
    size,price = map(int,input().split())
   
    if count[size] > 0:
        total = total + price
        count[size] -= 1
        
print(total)
