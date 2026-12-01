"""Day 5 - Intersection Node of Two Linked Lists (Tesla)

[1] Simple: for each node in A scan B.                Time O(m*n), Space O(1)
[2] Better: hash set of A's nodes (by identity).      Time O(m+n), Space O(m)
[3] Best: two pointers, switch heads at the end.      Time O(m+n), Space O(1)
Interview points: why pointers meet after m+n steps (equal path length); no-intersection ends at None together.
"""

class Node:
    def __init__(self, v): self.v, self.next = v, None

def brute(a, b):
    while a:
        p = b
        while p:
            if p is a: return a
            p = p.next
        a = a.next
    return None

def hashed(a, b):
    seen = set()
    while a: seen.add(id(a)); a = a.next
    while b:
        if id(b) in seen: return b
        b = b.next
    return None

def two_pointers(a, b):
    p, q = a, b
    while p is not q:
        p = p.next if p else b
        q = q.next if q else a
    return p

if __name__ == "__main__":
    c = Node(8); c.next = Node(9)
    a = Node(1); a.next = Node(2); a.next.next = c
    b = Node(5); b.next = c
    x = Node(1); y = Node(2)
    for f in (brute, hashed, two_pointers):
        assert f(a, b) is c
        assert f(x, y) is None
    print("day05 ok")
