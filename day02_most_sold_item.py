"""
Most Sold Item

TASK:
Return the item sold most often, or None if the list is
empty. In a tie, the item listed first wins.

APPROACH:
Count each item in a dictionary,
then keep the one with the highest count.

Time complexity:  O(n)
Space complexity: O(n)
"""


def top_item(lst):
    """Return the most sold item in lst, or None."""
    if not lst:
        return None
    counter_dict = {}
    for x in lst:
        counter_dict[x] = counter_dict.get(x, 0) + 1
    top = 0
    best = None
    for item, count in counter_dict.items():
        if count > top:
            top = count
            best = item
    return best


# tests
print(top_item(["bread", "milk", "bread", "eggs", "bread", "milk"]))  # bread
print(top_item(["soap"]))  # soap
print(top_item([]))        # None
