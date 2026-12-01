'''
You are given an array of integers nums and an integer target, return indices 
of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may 
not use the same element twice.

You can return the answer in any order.

https://leetcode.com/problems/two-sum/
'''


# First Approach [O(n^2)]
def twoSum1(nums, target):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return [i, j]

# Second Approach [O(n)]
def twoSum2(nums, target):
    hashmap = {}

    # Populate the hashmap
    for i in range(len(nums)):
        hashmap[nums[i]] = i

    # Search for the remainder in the hashmap
    for i in range(len(nums)):
        remainder = target - nums[i]
        if remainder in hashmap and hashmap[remainder] != i:
            return [i, hashmap[remainder]]

# Third Approach [O(n)]
def twoSum3(nums, target):
    hashmap = {}

    # Iterate through the entire array
    for i in range(len(nums)):
        remainder = target - nums[i]

        # Search for the remainder in the hashmap
        if remainder in hashmap:
            return [i, hashmap[remainder]]

        # Add the number and index to the hashmap
        hashmap[nums[i]] = i