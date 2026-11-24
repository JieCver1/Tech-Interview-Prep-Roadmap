"""Hash Map — tested Python solutions. Run tests with: python -m pytest tests/"""
import heapq, random
from collections import defaultdict, Counter, deque, OrderedDict
from solutions.structures import ListNode, TreeNode, Node

# LC 1
def twoSum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i


# LC 49
def groupAnagrams(strs):
    groups = defaultdict(list)
    for s in strs:
        count = [0] * 26
        for c in s:
            count[ord(c) - 97] += 1
        groups[tuple(count)].append(s)
    return list(groups.values())


# LC 347
def topKFrequent(nums, k):
    buckets = [[] for _ in range(len(nums) + 1)]
    for x, f in Counter(nums).items():
        buckets[f].append(x)
    res = []
    for f in range(len(buckets) - 1, 0, -1):
        for x in buckets[f]:
            res.append(x)
            if len(res) == k:
                return res


# LC 238
def productExceptSelf(nums):
    n = len(nums)
    res = [1] * n
    pre = 1
    for i in range(n):
        res[i] = pre
        pre *= nums[i]
    suf = 1
    for i in range(n - 1, -1, -1):
        res[i] *= suf
        suf *= nums[i]
    return res
