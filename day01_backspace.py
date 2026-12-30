"""
Backspace String

TASK:
Each '#' deletes the character before it.
Return the text that is left.

APPROACH:
Use a list as a stack: push each character,
and pop the last one on '#'.

Time complexity:  O(n)
Space complexity: O(n)
"""


def clean(s):
    """Return s after applying every '#' backspace."""
    result = []
    for character in s:
        if  character == '#':
            if result:
                result.pop()
        else:
            result.append(character)
    return "".join(result)


# tests
print(clean("abc#d#e"))  # abe
print(clean("ab##"))     # empty
print(clean("#a"))       # a
