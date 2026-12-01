/*
You are given an array of integers nums and an integer target, return indices 
of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may 
not use the same element twice.

You can return the answer in any order.

https://leetcode.com/problems/two-sum/
*/

class Solution {
    // First approach [O(n^2)]
    func twoSum1(_ nums: [Int], _ target: Int) -> [Int] {
        for i in 0...(nums.count - 1) {
            for j in (i +  1)..<nums.count {
                if nums[i] + nums[j] == target {
                    return [i, j]
                }
            }
        }
        return []   // The function must return an array of integers
    }

    // Second approach [O(n)]
    func twoSum2(_ nums: [Int], _ target: Int) -> [Int] {
        var hashmap = [Int: Int]()

        for i in 0...(nums.count - 1) {
            hashmap[nums[i]] = i
        }

        for i in 0...(nums.count - 1) {
            let remainder = target - nums[i]
            // Search for the remainder in the hashmap by checking it is not nil
            // This could also be "if let index = hashmap[remainder], index != i"
            if hashmap[remainder] != nil && hashmap[remainder] != i {
                // Force unwrap the value since we already verified it is not nil
                return [i, hashmap[remainder]!]
            }
        }

        return []
    }

    // Third approach [O(n)]
    func twoSum3(_ nums: [Int], _ target: Int) -> [Int] {
        var hashmap = [Int: Int]()

        for i in 0..<nums.count {
            let remainder = target - nums[i]

            // Search for the remainder in the hashmap by checking it is not nil
            if let index = hashmap[remainder] {
                return [i, index]
            }

            hashmap[nums[i]] = i
        }

        return []
    }

}