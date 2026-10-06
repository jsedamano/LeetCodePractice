'''
Given an integer array "nums", return true if any value appears at least
twice in the array, and return false if every element is distinct
'''

# Approach zero
def containsDuplicate0(nums):
    map = {}
    for num in nums:
        if num in map:
            return True
        else:
            map[num] = 1
    return False

# First approach [O(n)]
def containsDuplicate1(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False

# Second approach [O(n log n)]
def containsDuplicate2(nums):
    nums_sort = sorted(nums)
    for i in range(len(nums_sort) - 1):
        if nums_sort[i] == nums_sort[i + 1]:
            return True
    return False

# Third approach
def containsDuplicate3(nums):
    return len(nums) != len(set(nums))


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        ([], False),
        ([1], False),
        ([1, 2, 3, 4], False),
        ([1, 1], True),
        ([1, 2, 3, 1], True),
        ([1, 2, 2, 3], True),
        ([1, 1, 1, 1], True),
        ([0, 0], True),
        ([0, 1, 2, 3], False),
        ([-1, -1], True),
        ([-1, 1], False),
        ([-1, -2, -3, -1], True),
        ([10, 20, 30, 40, 50], False),
        ([10, 20, 30, 40, 10], True),
        ([1000000, 2000000, 1000000], True),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 1], True),
    ]
    functions = [containsDuplicate0, containsDuplicate1, containsDuplicate2, containsDuplicate3]
    for nums, expected in test_cases:
        for fn in functions:
            assert fn(nums) == expected, \
                f"❌ {fn.__name__} failed for nums={nums}"
    print("✅ All tests passed!")
test_solution()