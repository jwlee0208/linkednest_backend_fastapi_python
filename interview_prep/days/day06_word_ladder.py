"""Day 6 - Word Ladder (Bloomberg, Rippling)   N words, length L

[1] Simple: BFS, compare each word with all others.   Time O(N^2 * L), Space O(N)
[2] Better: BFS with wildcard buckets "h*t".         Time O(N * L^2), Space O(N * L^2)
[3] Best: bidirectional BFS (expand smaller frontier). Same worst case, far fewer nodes in practice.
Interview points: why BFS (shortest path, unweighted); remove visited words from the set; return length in words.
"""
from collections import deque, defaultdict

def naive(begin, end, words):
    ws = set(words)
    if end not in ws: return 0
    q, seen = deque([(begin, 1)]), {begin}
    while q:
        w, d = q.popleft()
        if w == end: return d
        for o in ws:
            if o not in seen and sum(a != b for a, b in zip(w, o)) == 1:
                seen.add(o); q.append((o, d + 1))
    return 0

def buckets(begin, end, words):
    ws = set(words)
    if end not in ws: return 0
    g = defaultdict(list)
    for w in ws | {begin}:
        for i in range(len(w)): g[w[:i] + "*" + w[i+1:]].append(w)
    q, seen = deque([(begin, 1)]), {begin}
    while q:
        w, d = q.popleft()
        if w == end: return d
        for i in range(len(w)):
            for o in g[w[:i] + "*" + w[i+1:]]:
                if o not in seen: seen.add(o); q.append((o, d + 1))
    return 0

def bidirectional(begin, end, words):
    ws = set(words)
    if end not in ws: return 0
    a, b, d = {begin}, {end}, 1
    ws.discard(begin)
    while a and b:
        if len(a) > len(b): a, b = b, a
        nxt = set()
        for w in a:
            for i in range(len(w)):
                for c in "abcdefghijklmnopqrstuvwxyz":
                    n = w[:i] + c + w[i+1:]
                    if n in b: return d + 1
                    if n in ws: ws.discard(n); nxt.add(n)
        a, d = nxt, d + 1
    return 0

if __name__ == "__main__":
    W = ["hot", "dot", "dog", "lot", "log", "cog"]
    for f in (naive, buckets, bidirectional):
        assert f("hit", "cog", W) == 5
        assert f("hit", "cog", W[:-1]) == 0
    print("day06 ok")
