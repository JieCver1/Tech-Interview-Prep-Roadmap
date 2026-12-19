# 06 · Linked List

**When to use:** in-place pointer rewiring, reversing lists, merging sorted lists, or detecting cycles / finding the middle with fast & slow pointers

**Picture:** A chain of train cars linked only to the next car—use a dummy engine at the front and save `nxt` before unhooking any coupler.

**Template:**
```python
prev, curr = None, head
while curr:
    nxt = curr.next
    curr.next = prev
    prev, curr = curr, nxt
return prev
```

**Typical Complexity:** `O(n)` time, `O(1)` space

[All patterns](../README.md) · [Open notebook](06-linked-list.ipynb)

**Problems:**
- [ ] LC 206 · Reverse Linked List *(Easy)*
- [ ] LC 21 · Merge Two Sorted Lists *(Easy)*
- [ ] LC 141 · Linked List Cycle *(Easy)*
- [ ] LC 19 · Remove Nth Node From End of List *(Medium)*

**Common mistakes:**
- Overwriting `curr.next` before saving `nxt = curr.next`
- Forgetting a `dummy = ListNode(0)` node when the head itself may change or be removed
- Checking `fast.next.next` without first checking `fast and fast.next`
