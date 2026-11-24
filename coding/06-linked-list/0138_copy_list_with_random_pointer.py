"""
LC 138 · Copy List with Random Pointer · Medium
https://leetcode.com/problems/copy-list-with-random-pointer/

Pattern:    hash map old→new (same idea as Clone Graph)
Complexity: O(n) time, O(n) space.
"""
from common import Node


def copyRandomList(head):
    copies = {None: None}
    cur = head
    while cur:
        copies[cur] = Node(cur.val)
        cur = cur.next
    cur = head
    while cur:
        copies[cur].next = copies[cur.next]
        copies[cur].random = copies[cur.random]
        cur = cur.next
    return copies[head]


def test_copy_list_with_random_pointer():
    a, b = Node(1), Node(2); a.next = b; a.random = b; b.random = b
    cp = copyRandomList(a)
    assert cp is not a and cp.random is cp.next and cp.next.random is cp.next
    assert copyRandomList(None) is None
