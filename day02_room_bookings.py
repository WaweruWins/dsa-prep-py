"""
TASK: Room bookings

A meeting room has a list of bookings, each as
[start, end], in no particular order.
Combine bookings that overlap or touch, and return
the busy periods from earliest to latest.

Before coding, answer:
1. What would make this easier to do by hand?
2. What do I need to remember as I go?

Answer:


Time complexity:
Space complexity:
"""

def busy_periods(bookings):
    pass  # replace with your code


# tests (expected result is in the comment)
print(busy_periods([[1, 3], [8, 10], [2, 6]]))  # [[1, 6], [8, 10]]
print(busy_periods([[9, 10], [10, 11]]))        # [[9, 11]]
print(busy_periods([[1, 10], [2, 3]]))          # [[1, 10]]
print(busy_periods([[5, 6], [1, 2]]))           # [[1, 2], [5, 6]]
print(busy_periods([]))                         # []