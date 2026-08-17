Assignment
This repository contains my solutions for the two problems given in the assessment.

Problem 1 - First Non-Repeating Character
In this problem, we have to find the first character in a string which occurs only once.

For example:

Input: swiss

Output: w

I used a dictionary to count how many times each character occurs. After that, I checked the string again to find the first character whose count is 1.

Time Complexity: O(n)

Space Complexity: O(n)

Problem 2 - Find the Missing Number
In this problem, one number is missing from a sequence of numbers from 1 to N+1.

For example:

Input: 1 2 4 5 6

Output: 3

I calculated the sum of all numbers from 1 to N+1 and then subtracted the sum of the numbers present in the array.

Time Complexity: O(n)

Space Complexity: O(1)

How to Run
First make sure Python is installed.

For Problem 1:

python problem-1.py

For Problem 2:

python problem-2.py

Files
problem-1.py - First Non-Repeating Character solution

problem-2.py - Missing Number solution

README.md - Information about the solutions
