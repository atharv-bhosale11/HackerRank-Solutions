"""
          A
          |\
          | \
          |  \
          |   \
          |    M
          |   / \
      90° |  /   \
          | /     \
          B--------C
           ∠MBC
           
Problem Statement
ABC is a right triangle, 90° at B.

Point M is the midpoint of the hypotenuse AC.

You are given the lengths AB and BC.

Your task is to find ∠MBC (angle MBC, as shown in the figure) in degrees.
Diagram
(Refer to the triangle diagram above.)
Input Format
- The first line contains the length of side AB.
- The second line contains the length of side BC.
Constraints
- 0 < AB ≤ 100
- 0 < BC ≤ 100
- Lengths AB and BC are natural numbers.
Output Format
Output ∠MBC in degrees.

Note: Round the angle to the nearest integer.
Rounding Examples
- If angle is 56.5000001°, output 57°.
- If angle is 56.5000000°, output 57°.
- If angle is 56.4999999°, output 56°.
Sample Input
10
10
Sample Output
45°
"""

import math

AB = int(input())
BC = int(input())

angle = math.atan(AB / BC)

angle = math.degrees(angle)

print(round(angle) , chr(176), sep = '')
