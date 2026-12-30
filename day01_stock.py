"""
Best Time to Buy and Sell Stock

TASK:
Each number is the price on one day. Buy once, sell later.
Return the biggest profit, or 0 if there is none.

APPROACH:
In one pass, track the lowest price so far
and the best profit so far.

Time complexity:  O(n)
Space complexity: O(1)
"""


def max_profit(prices):
    """Return the biggest profit from one buy and one sell."""
    if not prices:
        return 0
    lowest = prices[0]
    best = 0
    for price in prices:
        if price < lowest:
            lowest = price
        else:
            if price - lowest > best:
                best = price - lowest
    return best


# tests
print(max_profit([7, 1, 5, 3, 6, 4]))  # 5 (buy at 1, sell at 6)
print(max_profit([7, 6, 4, 3, 1]))     # 0
print(max_profit([2, 4, 1]))           # 2
