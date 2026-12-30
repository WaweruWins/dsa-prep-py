"""
First Unique Character

TASK:
Return the first character that appears only once,
or None if there is none.

APPROACH:
Count each character in a dictionary, then return
the first one with a count of 1.

Time complexity:  O(n)
Space complexity: O(n)
"""


def first_unique(s):
    """Return the first non-repeating character in s, or None."""
    store = {}
    for i in s:
        store[i] = store.get(i,0)+1
    for k, val in store.items():
        if val == 1:
            return k
    return None


# tests
print(first_unique("swiss"))     # w
print(first_unique("aabb"))      # None
print(first_unique("python"))    # p
