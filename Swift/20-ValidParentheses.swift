/*
Given a string s containing just the characters '(', ')', '{', '}', 
'[' and ']', determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.


https://leetcode.com/problems/valid-parentheses/
*/

class Solution {
    // Stack + Hashmap
    func isValid1(_ s: String) -> Bool {
        // Create a hashmap with the parentheses pairs
        let pairs: [Character: Character] = [
            ")": "(",
            "}": "{",
            "]": "["
        ]

        // Create an empty stack
        var stack = [Character]()

        // Iterate through the string
        for char in s {
            // Check if char is a closing parentheses
            if pairs[char] != nil {
                // Check if the stack is empty or if the top doesn't match
                if stack.isEmpty || stack.last != pairs[char] {
                    return false
                }

                // Remove the successfully matched parentheses
                stack.removeLast()
            } else {
                // Push opening parentheses into the stack
                stack.append(char)
            }
        }

        // Check if the stack is empty
        return stack.isEmpty
    }
}


// --------------------------------
// Tests (execute with "swift 20-ValidParentheses.swift")
func testSolution() {
    let solution = Solution()

    let testCases: [(String, Bool)] = [
        ("()", true),
        ("{}", true),
        ("[]", true),
        ("()[]{}", true),
        ("(]", false),
        ("(}", false),
        ("[)", false),
        ("([)]", false),
        ("([])", true),
        ("({[]})", true),
        ("{[()]}", true),
        ("{[(])}", false),
        ("((()))", true),
        ("((((()))))", true),
        ("()()()()()", true),
        ("({})[()]", true),
        ("((())", false),
        ("(()))", false),
        ("(((", false),
        (")))", false),
        (")(", false),
        ("(", false),
        ("]", false),
        ("", true),
        ("()[]{}(", false),
        ("()[]{}]", false),
        (String(repeating: "(", count: 1000) +
         String(repeating: ")", count: 1000), true),
        (String(repeating: "(", count: 1000) +
         String(repeating: ")", count: 999), false),
        (String(repeating: "()[]{}", count: 1000), true),
        (String(repeating: "(", count: 1000) +
         String(repeating: "]", count: 1000), false)
    ]

    let functions: [(String, (String) -> Bool)] = [
        ("isValid1", solution.isValid1)
    ]

    for (s, expected) in testCases {
        for (name, fn) in functions {
            let result = fn(s)

            assert(result == expected,
                "❌ \(name) failed for s=\(s): expected \(expected), got \(result)")
        }
    }

    print("✅ All tests passed!")
}

testSolution()