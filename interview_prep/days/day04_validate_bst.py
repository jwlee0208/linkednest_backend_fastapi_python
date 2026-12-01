"""Day 4 - Validate Binary Search Tree (SambaNova)

[1] Simple: inorder into a list, check strictly increasing.   Time O(n), Space O(n)
[2] Better: recursion carrying (lo, hi) bounds.               Time O(n), Space O(h)
[3] Iterative inorder with prev pointer (stack).              Time O(n), Space O(h)  (Morris traversal: O(1) space, mutates tree temporarily)
Interview points: the classic bug is comparing only to the parent; duplicates policy; INT_MIN/MAX sentinels -> use None.
"""
from typing import Optional

class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def inorder_list(root: Optional[Node]) -> bool:
    out = []
    def go(n):
        if n: go(n.left); out.append(n.val); go(n.right)
    go(root)
    return all(a < b for a, b in zip(out, out[1:]))

def bounds(root: Optional[Node]) -> bool:
    def go(n, lo, hi):
        if not n: return True
        if (lo is not None and n.val <= lo) or (hi is not None and n.val >= hi): return False
        return go(n.left, lo, n.val) and go(n.right, n.val, hi)
    return go(root, None, None)

def iterative(root: Optional[Node]) -> bool:
    stack, prev, cur = [], None, root
    while stack or cur:
        while cur:
            stack.append(cur); cur = cur.left
        cur = stack.pop()
        if prev is not None and cur.val <= prev: return False
        prev, cur = cur.val, cur.right
    return True

if __name__ == "__main__":
    good = Node(2, Node(1), Node(3))
    bad = Node(5, Node(1), Node(4, Node(3), Node(6)))
    trap = Node(5, Node(4), Node(6, Node(3), Node(7)))  # 3 is under right subtree of 5
    for t, want in [(None, True), (good, True), (bad, False), (trap, False), (Node(1, Node(1)), False)]:
        assert inorder_list(t) == bounds(t) == iterative(t) == want
    print("day04 ok")
