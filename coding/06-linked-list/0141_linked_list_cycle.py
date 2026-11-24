"""
LC 141 · Linked List Cycle · Easy
https://leetcode.com/problems/linked-list-cycle/

Pattern:    Floyd's fast & slow pointers
Complexity: O(n) time, O(1) space. A visited set also works but costs O(n) space.
"""
from common import build_list


def hasCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False


def test_linked_list_cycle():
    h = build_list([3,2,0,-4]); h.next.next.next.next = h.next
    assert hasCycle(h)
    assert not hasCycle(build_list([1,2]))
