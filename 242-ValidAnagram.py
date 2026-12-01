'''
Given two strings s and t, return true if t is an anagram of s, and 
false otherwise.

Example 1:
Input: s = "anagram", t = "nagaram"
Output: true

Example 2:
Input: s = "rat", t = "car"
Output: false

https://leetcode.com/problems/valid-anagram/
'''

# First approach [O(n^2)]
def isAnagram1(s, t):
    if len(s) != len(t):
        return False

    for char in s:
        if s.count(char) != t.count(char):
            return False

    return True

# Second approach [O(n log n)]
def isAnagram2(s, t):
    return sorted(s) == sorted(t)

# Third approach [O(n)]
def isAnagram3(s, t):
    if len(s) != len(t):
        return False

    hashmap1 = {}
    hashmap2 = {}

    for char in s:
        if char in hashmap1:
            hashmap1[char] += 1
        else:
            hashmap1[char] = 1
        
    for char in t:
        if char in hashmap2:
            hashmap2[char] += 1
        else:
            hashmap2[char] = 1

    return hashmap1 == hashmap2

# Fourth approach [O(n)]
def isAnagram4(s, t):
    if len(s) != len(t):
        return False

    hashmap1 = {}
    hashmap2 = {}

    for char in s:
        hashmap1[char] = hashmap1.get(char, 0) + 1

    for char in t:
        hashmap2[char] = hashmap2.get(char, 0) + 1

    return hashmap1 == hashmap2

# Fifth approach [O(n)]
def isAnagram5(s, t):
    if len(s) != len(t):
        return False

    hashmap = {}

    # Populate the hashmap with the characters of s
    for char in s:
        hashmap[char] = hashmap.get(char, 0) + 1

    # Search for each char of t in the hashmap
    for char in t:
        if char not in hashmap or hashmap[char] == 0:
            return False

        # Decrement the char value by 1
        hashmap[char] -= 1

    return True


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
        ("a", "a", True),
        ("a", "b", False),
        ("ab", "ba", True),
        ("ab", "ac", False),
        ("abc", "cba", True),
        ("abc", "abcd", False),
        ("abcd", "abc", False),
        ("aabb", "bbaa", True),
        ("aabb", "aaab", False),
        ("aaaa", "aaaa", True),
        ("aaaa", "aaab", False),
        ("listen", "silent", True),
        ("hello", "world", False),
        ("binary", "brainy", True),
        ("aacc", "ccac", False),
        ("abcde", "edcba", True),
        ("abcde", "abcdf", False),
        ("", "", True),
        ("a", "", False),
        ("", "a", False),
        ("abcdefghijklmnopqrstuvwxyz", 
         "zyxwvutsrqponmlkjihgfedcba", True),
        ("a" * 1000 + "b" * 1000, 
         "b" * 1000 + "a" * 1000, True),
        ("a" * 1000 + "b", "a" * 1001, False),
    ]

    functions = [
        isAnagram1,
        isAnagram2,
        isAnagram3,
        isAnagram4,
        isAnagram5
    ]

    for s, t, expected in test_cases:
        for fn in functions:
            result = fn(s, t)
            assert result == expected, \
                f"❌ {fn.__name__} failed for s={s}, t={t}: expected {expected}, got {result}"

    print("✅ All tests passed!")

test_solution()