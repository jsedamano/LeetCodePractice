'''
You are given the heads of two sorted linked lists list1 and list2.

Merge the two lists into one sorted list. The list should be made by splicing 
together the nodes of the first two lists.

Return the head of the merged linked list.

https://leetcode.com/problems/merge-two-sorted-lists/
'''

# Definition for singly-linked list (PROVIDED)
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# First Approach [O(n)]
def mergeTwoLists1(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val < list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    if list1:
        tail.next = list1
    elif list2:     # We could also just use "else", since it would just append the empty list2
        tail.next = list2

    return dummy.next

# Second Approach [O(n)]
def mergeTwoLists2(list1, list2):
    dummy = ListNode()
    tail = dummy

    while list1 and list2:
        if list1.val < list2.val:
            tail.next = list1
            list1 = list1.next
        else:
            tail.next = list2
            list2 = list2.next
        tail = tail.next

    tail.next = list1 if list1 else list2

    return dummy.next


# --------------------------------
# Tests
def test_solution():

    # Convert Python list to linked list
    def build_list(values):
        dummy = ListNode()
        tail = dummy

        for val in values:
            tail.next = ListNode(val)
            tail = tail.next

        return dummy.next

    # Convert linked list to Python list
    def to_list(head):
        result = []

        while head:
            result.append(head.val)
            head = head.next

        return result

    test_cases = [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
        ([0], [], [0]),
        ([1], [2], [1, 2]),
        ([2], [1], [1, 2]),
        ([1], [1], [1, 1]),
        ([0], [0], [0, 0]),
        ([1, 2], [3, 4], [1, 2, 3, 4]),
        ([3, 4], [1, 2], [1, 2, 3, 4]),
        ([1, 3, 5], [2, 4, 6], [1, 2, 3, 4, 5, 6]),
        ([2, 4, 6], [1, 3, 5], [1, 2, 3, 4, 5, 6]),
        ([1, 1, 1], [1, 1, 1], [1, 1, 1, 1, 1, 1]),
        ([1, 2, 3], [1, 2, 3], [1, 1, 2, 2, 3, 3]),
        ([1], [2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], [6], [1, 2, 3, 4, 5, 6]),
        ([5], [1, 2, 3, 4], [1, 2, 3, 4, 5]),
        ([-3, -1, 2], [-2, 0, 3], [-3, -2, -1, 0, 2, 3]),
        ([-5, -3, -1], [-4, -2, 0], [-5, -4, -3, -2, -1, 0]),
        ([0, 0, 0], [0, 0], [0, 0, 0, 0, 0]),
        ([1, 5, 10], [2, 3, 4, 6, 7, 8, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]),
        ([1, 2, 3, 4, 5], [], [1, 2, 3, 4, 5]),
        ([], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ]

    functions = [mergeTwoLists1, mergeTwoLists2]

    for values1, values2, expected in test_cases:
        for fn in functions:
            list1 = build_list(values1)
            list2 = build_list(values2)

            result = to_list(fn(list1, list2))

            assert result == expected, \
                f"❌ {fn.__name__} failed for list1={values1}, list2={values2}. Expected {expected}, got {result}"

    print("✅ All tests passed!")

test_solution()