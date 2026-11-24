import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from solutions.hash_map import *
from solutions.sliding_window_two_pointers import *
from solutions.stack import *
from solutions.linked_list import *
from solutions.intervals import *
from solutions.design import *
from solutions.trees import *
from solutions.graphs import *
from solutions.heap_binary_search import *
from solutions.structures import *

def test_all():
    
    def mk(vals):
        d = t = ListNode()
        for v in vals:
            t.next = ListNode(v); t = t.next
        return d.next
    def tolist(h):
        out = []
        while h: out.append(h.val); h = h.next
        return out
    
    assert twoSum([2,7,11,15], 9) == [0,1]
    assert twoSum([3,3], 6) == [0,1]
    assert sorted(map(sorted, groupAnagrams(["eat","tea","tan","ate","nat","bat"]))) == sorted(map(sorted, [["bat"],["nat","tan"],["ate","eat","tea"]]))
    assert sorted(topKFrequent([1,1,1,2,2,3], 2)) == [1,2]
    assert topKFrequent([1], 1) == [1]
    assert productExceptSelf([1,2,3,4]) == [24,12,8,6]
    assert productExceptSelf([-1,1,0,-3,3]) == [0,0,9,0,0]
    for s, a in [("abcabcbb",3),("bbbbb",1),("pwwkew",3),("",0),("abba",2)]:
        assert lengthOfLongestSubstring(s) == a, s
    assert threeSum([-1,0,1,2,-1,-4]) == [[-1,-1,2],[-1,0,1]]
    assert threeSum([0,0,0,0]) == [[0,0,0]]
    assert isValid("()[]{}") and not isValid("(]") and not isValid("(") and not isValid("]") and isValid("{[]}")
    ms = MinStack(); ms.push(-2); ms.push(0); ms.push(-3)
    assert ms.getMin() == -3; ms.pop(); assert ms.top() == 0 and ms.getMin() == -2
    assert tolist(reverseList(mk([1,2,3,4,5]))) == [5,4,3,2,1]
    assert tolist(mergeTwoLists(mk([1,2,4]), mk([1,3,4]))) == [1,1,2,3,4,4]
    h = mk([3,2,0,-4]); h.next.next.next.next = h.next
    assert hasCycle(h) and not hasCycle(mk([1,2]))
    assert merge([[1,3],[2,6],[8,10],[15,18]]) == [[1,6],[8,10],[15,18]]
    assert merge([[1,4],[0,4]]) == [[0,4]]
    assert decodeString("3[a]2[bc]") == "aaabcbc"
    assert decodeString("3[a2[c]]") == "accaccacc"
    assert decodeString("10[a]") == "a"*10
    for C in (LRUCache, LRUCacheManual):
        c = C(2); c.put(1,1); c.put(2,2); assert c.get(1)==1
        c.put(3,3); assert c.get(2)==-1
        c.put(4,4); assert c.get(1)==-1 and c.get(3)==3 and c.get(4)==4
        c = C(2); c.put(2,1); c.put(2,2); assert c.get(2)==2
    u = UndergroundSystem()
    u.checkIn(45,"Leyton",3); u.checkIn(32,"Paradise",8); u.checkIn(27,"Leyton",10)
    u.checkOut(45,"Waterloo",15); u.checkOut(27,"Waterloo",20); u.checkOut(32,"Cambridge",22)
    assert u.getAverageTime("Paradise","Cambridge")==14 and u.getAverageTime("Leyton","Waterloo")==11
    t = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert maxDepth(t) == 3 and levelOrder(t) == [[3],[9,20],[15,7]]
    assert isValidBST(TreeNode(2, TreeNode(1), TreeNode(3)))
    assert not isValidBST(TreeNode(5, TreeNode(1), TreeNode(4, TreeNode(3), TreeNode(6))))
    assert not isValidBST(TreeNode(5, TreeNode(4), TreeNode(6, TreeNode(3), TreeNode(7))))
    assert not isValidBST(TreeNode(1, TreeNode(1)))
    n5, n1, n4 = TreeNode(5), TreeNode(1), TreeNode(4)
    n5.right = TreeNode(2, TreeNode(7), n4); root = TreeNode(3, n5, n1)
    assert lowestCommonAncestor(root, n5, n1) is root and lowestCommonAncestor(root, n5, n4) is n5
    assert numIslands([list("11000"),list("11000"),list("00100"),list("00011")]) == 3
    assert canFinish(2, [[1,0]]) and not canFinish(2, [[1,0],[0,1]])
    a, b, c, d = Node(1), Node(2), Node(3), Node(4)
    a.neighbors=[b,d]; b.neighbors=[a,c]; c.neighbors=[b,d]; d.neighbors=[a,c]
    ca = cloneGraph(a)
    assert ca is not a and [n.val for n in ca.neighbors]==[2,4] and ca.neighbors[0].neighbors[0] is ca
    for f in (findKthLargest, findKthLargestQS):
        assert f([3,2,1,5,6,4],2)==5 and f([3,2,3,1,2,4,5,5,6],4)==4
    assert kClosest([[1,3],[-2,2]],1)==[[-2,2]]
    assert sorted(kClosest([[3,3],[5,-1],[-2,4]],2))==sorted([[3,3],[-2,4]])
    for nums,t,a in [([4,5,6,7,0,1,2],0,4),([4,5,6,7,0,1,2],3,-1),([1],0,-1),([3,1],1,1),([5,1,3],5,0)]:
        assert search(nums,t)==a, (nums,t)
    rs = RandomizedSet()
    assert rs.insert(1) and not rs.remove(2) and rs.insert(2) and rs.getRandom() in (1,2)
    assert rs.remove(1) and not rs.insert(2) and rs.getRandom()==2
    x1, x2 = Node(1), Node(2); x1.next=x2; x1.random=x2; x2.random=x2
    cp = copyRandomList(x1)
    assert cp is not x1 and cp.random is cp.next and cp.next.random is cp.next and copyRandomList(None) is None
    
