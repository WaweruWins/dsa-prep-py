"""
Valid Anagram

TASK:
Return True if two words use exactly the same letters,
the same number of times.

APPROACH:
Count the letters of each word in its own dictionary,
then compare the two dictionaries.

Time complexity:  O(n + m), where n and m are the word lengths
Space complexity: O(n + m)
"""


def is_anagram(a, b):
    """Check whether b is an anagram of a."""
    count_a = {}
    for ch in a:
        count_a[ch] = count_a.get(ch,0)+1
    count_b = {}
    for ch in b:
        count_b[ch] = count_b.get(ch, 0) + 1
    return count_a == count_b


# tests
print(is_anagram("listen", "silent"))  # True
print(is_anagram("rat", "car"))        # False
print(is_anagram("aab", "ab"))         # False
