"""
Two Sum

TASK:
Return the positions of the two numbers that add up to
target. Assume there is exactly one answer.

APPROACH:
Store each number's position in a dictionary and look
up the partner (target - num) before saving.

Time complexity:  O(n)
Space complexity: O(n)
"""


def two_sum(nums, target):
    """Return the positions of two numbers that sum to target."""
    seen = {}   # number -> position
    for i, num in enumerate(nums):
        need = target - num
        if need in seen:
            return [seen[need], i]
        seen[num] = i


# tests
print(two_sum([2, 7, 11, 15], 9))  # [0, 1]
print(two_sum([3, 2, 4], 6))       # [1, 2]
print(two_sum([3, 3], 6))          # [0, 1]
