# Daily Interview Prep (one problem per day)

Routine for each day (~45 min):
1. Read only the title, solve with the **simplest approach** you can (10-15 min).
2. Say the time/space complexity out loud, name the bottleneck.
3. Improve it (data structure, pointers, pruning), then compare with `days/dayNN_*.py`.
4. Run `python days/dayNN_*.py` (asserts compare every approach to the same tests).

`python today.py` prints today's problem (start date stored in `START_DATE`).

| Day | Problem (source company) | Simple -> Improved |
|-----|--------------------------|--------------------|
| 1 | Longest Substring Without Repeating Characters (AMD) | O(n^2) -> sliding window O(n) |
| 2 | Min Stack (Bloomberg) | O(n) getMin -> O(1) with aux stack -> O(1) extra space |
| 3 | Number of Provinces (SambaNova) | DFS -> Union-Find |
| 4 | Validate BST (SambaNova) | inorder list O(n) space -> bounds O(h) |
| 5 | Intersection of Two Linked Lists (Tesla) | O(mn) -> hash O(m) space -> two pointers O(1) |
| 6 | Word Ladder (Bloomberg, Rippling) | O(N^2 L) -> buckets -> bidirectional BFS |
| 7+ | Riot "Aggregate Letter Values", Agoda problems | **pending** (see below) |

## Not yet covered
The fastprep.io pages (Riot problem, Agoda list) could not be fetched from this environment, so I did not guess their
statements. Paste the problem text and I will add them as `day07_*.py`, etc. The perixtar repo has hundreds more
(question-bank/page-2..4.md); titles above were verified from page-4. Further days can be drawn from there
(e.g. "Running Union Length after Interval Uploads", "Longest Anchored Song Chain") once statements are available.
