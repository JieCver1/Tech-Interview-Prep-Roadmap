# 06 · Linked List

**When to use:** rewiring pointers, merging, cycles, middle node

**Picture:** `dummy` is a fixed anchor before the head; `tail` walks and builds.

**Template:**
```python
dummy = tail = ListNode()          # anchor + builder
...
return dummy.next

slow = fast = head                 # fast & slow
while fast and fast.next:
    slow, fast = slow.next, fast.next.next
```

[All patterns](README.md) · [Repo home](../README.md)

**Problems:**
- [ ] LC 206. Reverse Linked List — explained below
- [ ] LC 21. Merge Two Sorted Lists — explained below
- [ ] LC 141. Linked List Cycle — explained below
- [ ] LC 138. Copy List with Random Pointer — explained below
- [ ] LC 19 Remove Nth Node From End

**Common mistakes:**
- Losing the rest of the list: save `next` before overwriting
- Returning `tail.next` instead of `dummy.next`
- Accessing `.next` on `None`

---

### 206. Reverse Linked List (Easy)

**Pattern:** pointer rewiring (prev / cur / next)

**Key logic:** walk the list and point each node's `next` back to `prev`. Save `next` before overwriting it. At the end `prev` is the new head.

**Complexity:** O(n) time, O(1) space.

**Pitfalls:** the Python one-liner `head.next, prev, head = prev, head, head.next` works because the right side is evaluated first. In an interview, the 4-line version is clearer:
```
nxt = cur.next; cur.next = prev; prev = cur; cur = nxt
```
**Follow-up:** the recursive version (`p = reverse(head.next); head.next.next = head; head.next = None; return p`) uses O(n) stack space.

```python
def reverseList(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next
    return prev
```

---

### 21. Merge Two Sorted Lists (Easy)

**Pattern:** dummy head + tail pointer

**Key logic:** a **dummy node** avoids special-casing the head. Repeatedly attach the smaller front node to `tail`. When one list runs out, attach the remainder of the other in one step.

**Complexity:** O(n + m) time, O(1) space (nodes are reused).

**Pitfalls:** return `dummy.next`, not `dummy`. This is the building block for Merge K Lists (heap) and merge sort on lists.

```python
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
```

---

### 141. Linked List Cycle (Easy)

**Pattern:** Floyd's fast & slow pointers

**Key logic:** `slow` moves 1 step and `fast` moves 2. If there is a cycle, `fast` gains one step per iteration inside the loop, so it must eventually land on `slow`. If there's no cycle, `fast` hits `None`.

**Complexity:** O(n) time, O(1) space. A visited set also works but costs O(n) space.

**Follow-up (LC 142, cycle start):** after they meet, reset one pointer to `head` and move both 1 step at a time. They meet at the cycle entry.

```python
def hasCycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False
```

---

### 138. Copy List with Random Pointer (Medium)

**Pattern:** hash map old→new (same idea as Clone Graph)

**Key logic:** the problem is that `random` can point forward to a node not created yet. Use two passes:
1. Create every copy, keyed by its original node.
2. Wire up `next` and `random` through the map.

Seeding the map with `{None: None}` removes the null checks.

**Complexity:** O(n) time, O(n) space.

**Follow-up (O(1) extra space):**
1. Interleave the copies: A → A' → B → B'.
2. Set `A'.random = A.random.next`.
3. Split the two lists apart.

Be able to describe it, even if you code the map version.

```python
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
```
