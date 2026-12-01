"""Day 3 - Number of Provinces (SambaNova)  [connected components of adjacency matrix]

[1] Simple: DFS from each unvisited city.           Time O(n^2), Space O(n) (recursion depth!)
[2] Better: Union-Find (path compression + rank).   Time O(n^2 * alpha(n)), Space O(n)
Interview points: recursion limit -> iterative stack/BFS; input is already O(n^2) so time can't beat that.
"""

def dfs(M):
    n, seen, cnt = len(M), [False] * len(M), 0
    for i in range(n):
        if seen[i]: continue
        cnt += 1
        stack = [i]; seen[i] = True
        while stack:
            u = stack.pop()
            for v in range(n):
                if M[u][v] and not seen[v]:
                    seen[v] = True; stack.append(v)
    return cnt

def union_find(M):
    n = len(M); p = list(range(n)); r = [0] * n
    def find(x):
        while p[x] != x:
            p[x] = p[p[x]]; x = p[x]
        return x
    comps = n
    for i in range(n):
        for j in range(i + 1, n):
            if M[i][j]:
                a, b = find(i), find(j)
                if a != b:
                    if r[a] < r[b]: a, b = b, a
                    p[b] = a
                    if r[a] == r[b]: r[a] += 1
                    comps -= 1
    return comps

if __name__ == "__main__":
    for M, want in [([[1,1,0],[1,1,0],[0,0,1]], 2), ([[1,0],[0,1]], 2), ([[1]], 1), ([[1,1,1],[1,1,1],[1,1,1]], 1)]:
        assert dfs(M) == union_find(M) == want
    print("day03 ok")
