"""
PROBLEM: Two Sum (HashMap Pattern)

Given an array of integers nums and an integer target,
return the indices of the two numbers such that they add up to target.

You may assume that each input has exactly one solution,
and you may not use the same element twice.

Example:

Input:
nums = [2, 7, 11, 15]
target = 9

Output:
[0, 1]

Explanation:
nums[0] + nums[1] = 2 + 7 = 9

PATTERN: HashMap lookup
CLUE: pair sum, find two numbers, target sum
"""



nums = [2, 7, 11, 15]
target = 9

seen = {}

for i, num in enumerate(nums):
    diff = target - num

    if diff in seen:
        print([seen[diff], i])
        break

    seen[num] = i