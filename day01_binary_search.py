"""
Binary Search

TASK:
Given a sorted list, return the position of target,
or -1 if it is not there.

APPROACH:
Keep a left and right position. Check the middle
and discard the half that cannot hold the target.

Time complexity:  O(log n)
Space complexity: O(1)
"""


def search(nums, target):
    """Return the position of target in sorted nums, or -1."""
    left = 0
    right = len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


# tests
print(search([-1, 0, 3, 5, 9, 12], 9))  # 4
print(search([-1, 0, 3, 5, 9, 12], 2))   # -1
print(search([5], 5))                 # 0
