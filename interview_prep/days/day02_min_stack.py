"""Day 2 - Min Stack (Bloomberg)

[1] Simple: getMin scans the stack.                 push/pop O(1), getMin O(n), Space O(n)
[2] Better: parallel stack of running minimums.     all O(1), Space O(n) extra
[3] Space trick: store (x - min) in one stack.      all O(1), extra Space O(1)
Interview points: duplicates of the min value; overflow in fixed-width languages for [3].
"""

class MinStackNaive:
    def __init__(self): self.s = []
    def push(self, x): self.s.append(x)
    def pop(self): return self.s.pop()
    def top(self): return self.s[-1]
    def get_min(self): return min(self.s)

class MinStack:
    def __init__(self): self.s, self.m = [], []
    def push(self, x):
        self.s.append(x)
        self.m.append(x if not self.m else min(x, self.m[-1]))
    def pop(self):
        self.m.pop(); return self.s.pop()
    def top(self): return self.s[-1]
    def get_min(self): return self.m[-1]

class MinStackDiff:
    def __init__(self): self.s, self.min = [], 0
    def push(self, x):
        if not self.s:
            self.s.append(0); self.min = x
        else:
            self.s.append(x - self.min)
            if x < self.min: self.min = x
    def pop(self):
        d = self.s.pop()
        if d < 0:
            self.min -= d  # restore previous min
    def top(self):
        d = self.s[-1]
        return self.min if d < 0 else self.min + d
    def get_min(self): return self.min

if __name__ == "__main__":
    for cls in (MinStackNaive, MinStack, MinStackDiff):
        st = cls()
        for x in (5, 3, 3, 7, 1):
            st.push(x)
        assert st.get_min() == 1 and st.top() == 1
        st.pop(); assert st.get_min() == 3 and st.top() == 7
        st.pop(); st.pop(); assert st.get_min() == 3
        st.pop(); assert st.get_min() == 5
    print("day02 ok")
