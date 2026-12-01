"""Day 1 - Longest Substring Without Repeating Characters (AMD)

[1] Simple: check every substring for duplicates.   Time O(n^3) (O(n^2) with early break), Space O(min(n, sigma))
[2] Better: sliding window + last-seen index map.   Time O(n), Space O(min(n, sigma))
Interview points: why the left pointer never moves backward; array[128] instead of dict when ASCII.
"""

def brute(s: str) -> int:
    best = 0
    for i in range(len(s)):
        seen = set()
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen.add(s[j])
        best = max(best, len(seen))
    return best

def optimal(s: str) -> int:
    last, left, best = {}, 0, 0
    for right, ch in enumerate(s):
        if ch in last and last[ch] >= left:
            left = last[ch] + 1
        last[ch] = right
        best = max(best, right - left + 1)
    return best

if __name__ == "__main__":
    for s, want in [("", 0), ("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3), ("abba", 2)]:
        assert brute(s) == optimal(s) == want, s
    print("day01 ok")
