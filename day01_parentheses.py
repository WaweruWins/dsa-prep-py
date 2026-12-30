"""
Valid Parentheses

TASK:
Given a string of brackets, return True if each one is
closed by the same type, in the right order.

APPROACH:
Push opening brackets onto a stack. Each closing bracket
must match the top. The stack must end empty.

Time complexity:  O(n)
Space complexity: O(n)
"""


def is_valid(s):
    """Return True if the brackets in s are valid."""
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for character in s:
        if character in pairs:
            if not stack or stack.pop() != pairs[character]:
                return False
        else:
            stack.append(character)
    return not stack   # True only if nothing is left open


# tests
print(is_valid("()[]{}"))  # True
print(is_valid("(]"))      # False
print(is_valid("(("))      # False
