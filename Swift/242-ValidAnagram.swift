/*
Given two strings s and t, return true if t is an anagram of s, and 
false otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false

https://leetcode.com/problems/valid-anagram/
*/

class Solution {
    // Two hashmaps
    func isAnagram1(_ s: String, _ t: String) -> Bool {
        if s.count != t.count {
            return false
        }

        var hashmap1 = [Character: Int]()
        var hashmap2 = [Character: Int]()

        for char in s {
            if hashmap1[char] != nil {
                // Dictionary lookups return an Int? because the key might not exist.
                // The ! force-unwraps the optional, allowing us to increment its value.
                hashmap1[char]! += 1
            } else {
                hashmap1[char] = 1
            }
        }

        for char in t {
            if hashmap2[char] != nil {
                // Dictionary lookups return an Int? because the key might not exist.
                // The ! force-unwraps the optional, allowing us to increment its value.
                hashmap2[char]! += 1
            } else {
                hashmap2[char] = 1
            }
        }

        return hashmap1 == hashmap2
    }

    // Two hashmaps, simplified
    func isAnagram2(_ s: String, _ t: String) -> Bool {
        if s.count != t.count {
            return false
        }

        var hashmap1 = [Character: Int]()
        var hashmap2 = [Character: Int]()

        for char in s {
            // dictionary[key, default: defaultValue]
            hashmap1[char] = hashmap1[char, default: 0] + 1
        }

        for char in t {
            // dictionary[key, default: defaultValue]
            hashmap2[char] = hashmap2[char, default: 0] + 1
        }

        return hashmap1 == hashmap2
    }

    // One hashmap
    func isAnagram3(_ s: String, _ t: String) -> Bool {
        if s.count != t.count {
            return false
        }

        var hashmap = [Character: Int]()

        for char in s {
            hashmap[char, default: 0] += 1
        }

        for char in t {
            if hashmap[char] == nil || hashmap[char]! == 0 {
                return false
            }

            hashmap[char]! -= 1
        }

        return true
    }

    // Cleaner version of isAnagram3 (one hashmap)
    func isAnagram4(_ s: String, _ t: String) -> Bool {
        if s.count != t.count {
            return false
        }

        var hashmap = [Character: Int]()

        for char in s {
            hashmap[char, default: 0] += 1
        }

        for char in t {
            if hashmap[char, default: 0] == 0 {
                return false
            }

            hashmap[char, default: 0] -= 1
        }

        return true
    }

}