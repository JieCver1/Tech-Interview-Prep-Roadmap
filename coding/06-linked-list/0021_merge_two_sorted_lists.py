"""
LC 21 · Merge Two Sorted Lists · Easy
https://leetcode.com/problems/merge-two-sorted-lists/

Pattern:    dummy head + tail pointer
Complexity: O(n + m) time, O(1) space (nodes are reused).
"""
from common import ListNode, build_list, to_list


def mergeTwoLists(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def test_merge_two_sorted_lists():
    assert to_list(mergeTwoLists(build_list([1,2,4]), build_list([1,3,4]))) == [1,1,2,3,4,4]
    assert mergeTwoLists(None, None) is None
