"""
Valid Palindrome

TASK:
Return True if the text reads the same both ways,
ignoring spaces, punctuation and capitals.

APPROACH:
Keep only letters and digits in lowercase, join them,
and compare the string with its reverse.

Time complexity:  O(n)
Space complexity: O(n)
"""


def is_palindrome(s):
    """Return True if s is a palindrome."""
    word_store = []
    for x in s:
        if x.isalnum():
            word_store.append(x.lower())
    new_word_store = "".join(word_store)
    reversed_word = new_word_store[::-1]
    return new_word_store == reversed_word


# tests
print(is_palindrome("Race car"))  # True
print(is_palindrome("hello"))     # False
print(is_palindrome("A man, a plan, a canal: Panama"))  # True
