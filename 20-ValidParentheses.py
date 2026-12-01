'''
Given a string s containing just the characters '(', ')', '{', '}', 
'[' and ']', determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.


https://leetcode.com/problems/valid-parentheses/
'''

# First approach [O(n^2)]
def isValid1(s):
    # Keep checking the string for valid pairs
    while "()" in s or "{}" in s or "[]" in s:
        # If a pair is found, remove it
        s = s.replace("()", "")
        s = s.replace("{}", "")
        s = s.replace("[]", "")

    # The string is valid if all pairs have been deleted
    return s == ""

# Second approach [O(n)]
def isValid2(s):
    # Parentheses
    opening = ["(", "{", "["]
    closing = [")", "}", "]"]

    # Create an empty stack
    stack = []

    # Iterate through the string
    for char in s:
        # Append opening parentheses
        if char in opening:
            stack.append(char)
        else:
            # If the stack is empty, return false
            if not stack:
                return False

            # Store the top of the stack
            top = stack.pop()

            # The new char and the top should complement
            if char == closing[0] and top != opening[0]:
                return False
            elif char == closing[1] and top != opening[1]:
                return False
            elif char == closing[2] and top != opening[2]:
                return False

    # The string is valid if the stack is empty at the end
    return len(stack) == 0

# Third approach [O(n)]
def isValid3(s):
    opening = ["(", "{", "["]
    closing = [")", "}", "]"]
    stack = []

    for char in s:
        if char in opening:
            stack.append(char)
        else:
            if not stack:
                return False
            top = stack.pop()

            # .index() returns the position of the first occurrence
            # of an element in a list
            if opening.index(top) != closing.index(char):
                return False

    return len(stack) == 0

# Third approach [O(n)]
def isValid4(s):
    # Parentheses
    parentheses = {
        ")": "(",
        "}": "{",
        "]": "["
    }
    
    # Create an empty stack
    stack = []

    # Iterate through the string
    for char in s:
        # Check if char is a closing parentheses
        if char in parentheses:
            # Check if stack is empty or if the top doesn't match
            if not stack or stack[-1] != parentheses[char]:
                return False

            # Remove the successfully matched parentheses
            stack.pop()
        else:
            # Append opening parentheses
            stack.append(char)

    # Checks if the stack is empty
    return not stack


# --------------------------------
# Tests
def test_solution():
    test_cases = [
        ("()", True),
        ("{}", True),
        ("[]", True),
        ("()[]{}", True),
        ("(]", False),
        ("(}", False),
        ("[)", False),
        ("([)]", False),
        ("([])", True),
        ("({[]})", True),
        ("{[()]}", True),
        ("{[(])}", False),
        ("((()))", True),
        ("((((()))))", True),
        ("()()()()()", True),
        ("({})[()]", True),
        ("((())", False),
        ("(()))", False),
        ("(((", False),
        (")))", False),
        (")(", False),
        ("(", False),
        ("]", False),
        ("", True),
        ("()[]{}(", False),
        ("()[]{}]", False),
        ("(" * 1000 + ")" * 1000, True),
        ("(" * 1000 + ")" * 999, False),
        ("()[]{}" * 1000, True),
        ("(" * 1000 + "]" * 1000, False),
    ]

    functions = [
        isValid1,
        isValid2,
        isValid3,
        isValid4
    ]

    for s, expected in test_cases:
        for fn in functions:
            result = fn(s)
            assert result == expected, \
                f"❌ {fn.__name__} failed for s={s}: expected {expected}, got {result}"

    print("✅ All tests passed!")

test_solution()