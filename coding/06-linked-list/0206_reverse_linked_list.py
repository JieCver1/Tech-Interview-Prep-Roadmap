"""
LC 206 · Reverse Linked List · Easy
https://leetcode.com/problems/reverse-linked-list/

Pattern:    pointer rewiring (prev / cur / next)
Complexity: O(n) time, O(1) space.
"""
from common import ListNode, build_list, to_list


def reverseList(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev


def test_reverse_linked_list():
    assert to_list(reverseList(build_list([1,2,3,4,5]))) == [5,4,3,2,1]
    assert reverseList(None) is None
