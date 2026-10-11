'''
You are given an array prices where prices[i] is the price of a given 
stock on the ith day.

You want to maximize your profit by choosing a single day to buy one 
stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you 
cannot achieve any profit, return 0.

https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
'''

# Approach zero
def maxProfit0(prices):
    left = 0    # buy
    right = 1   # sell
    maxProfit = 0
    
    while right < len(prices):
        profit = prices[right] - prices[left]
        # Profitable
        if profit > 0:
            if profit > maxProfit:
                maxProfit = profit
        # Not profitable
        else:
            left = right    
        right += 1

    return maxProfit

# First approach [O(n)]
def maxProfit1(prices):
    left = 0    # buy
    right = 1   # sell
    maxProfit = 0

    while right < len(prices):
        # Profitable
        if prices[left] < prices[right]:
            profit = prices[right] - prices[left]
            maxProfit = max(maxProfit, profit)
        # Not profitable
        else:
            left = right
        # Increment right either way
        right += 1
        
    return maxProfit

# Second approach [O(n)]
def maxProfit2(prices):
    minPrice = prices[0]
    maxProfit = 0

    for price in prices:
        minPrice = min(minPrice, price)
        maxProfit = max(maxProfit, price - minPrice)

    return maxProfit


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1], 0),
        ([1, 2], 1),
        ([2, 1], 0),
        ([1, 1], 0),
        ([0, 0], 0),
        ([0, 1], 1),
        ([1, 0], 0),
        ([1, 2, 3, 4, 5], 4),
        ([5, 4, 3, 2, 1], 0),
        ([3, 3, 3, 3, 3], 0),
        ([2, 4, 1], 2),
        ([3, 2, 6, 5, 0, 3], 4),
        ([1, 5, 3, 6], 5),
        ([5, 1, 5, 1, 5], 4),
        ([10, 20, 30, 40, 50], 40),
        ([10, 20, 30, 40, 10], 30),
        ([10000, 0, 10000], 10000),
        ([8, 2, 6, 1, 9, 3, 10], 9),
    ]

    functions = [maxProfit0, maxProfit1, maxProfit2]

    for prices, expected in test_cases:
        for fn in functions:
            assert fn(prices) == expected, \
                f"❌ {fn.__name__} failed for prices={prices}. Expected {expected}, got {fn(prices)}"

    print("✅ All tests passed!")

test_solution()