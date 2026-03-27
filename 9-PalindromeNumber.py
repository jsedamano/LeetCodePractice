# Given an integer x, return true if x is a palindrome, and false otherwise.

# First approach
def isPalindrome1(x):
    if x < 0:
        return False
    s = str(x)
    count = len(s)
    midpoint = count // 2
    first_half = s[:midpoint]
    if count % 2 == 0:
        second_half = s[midpoint:]
    else:
        second_half = s[midpoint+1:]    # ignore middle digit
    return first_half == second_half[::-1]

# Second approach
def isPalindrome2(x):
    if x < 0:
        return False
    s = str(x)
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True

# Third approach
def isPalindrome3(x):
    return str(x) == str(x)[::-1]

# Fourth approach
def isPalindrome4(x):
    if x < 0 or (x != 0 and x % 10 == 0):
        return False
    reversed_half = 0
    while x > reversed_half:
        digit = x % 10
        reversed_half = reversed_half * 10 + digit
        x //= 10

    # Even count: x == reversed_half
    # Odd count: x == reversed_half // 10
    return x == reversed_half or x == reversed_half // 10


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        (0, True),
        (1, True),
        (7, True),
        (10, False),
        (11, True),
        (121, True),
        (1221, True),
        (12321, True),
        (12345, False),
        (1001, True),
        (100, False),
        (-1, False),
        (-121, False),
        (2147447412, True),
        (2147483647, False),
    ]
    functions = [isPalindrome1, isPalindrome2, isPalindrome3, isPalindrome4]
    for x, expected in test_cases:
        for fn in functions:
            assert fn(x) == expected, f"{fn.__name__} failed for x={x}"
