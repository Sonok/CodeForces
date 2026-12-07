# Two pointers / sliding window

Status: in progress (4 solved)

## What it is
Two indices that only ever move forward. Total work O(n) because each pointer moves at most n times.

## Patterns and formulas
- **Sliding window.** Grow `r`, maintain a running sum/count/set. While the window is invalid, shrink `l`. Answer is updated after each `r`.
  ```
  for r in 0..n-1: add a[r]; while (bad) remove a[l++]; ans = max(ans, r-l+1)
  ```
- **Count of valid subarrays ending at r** is `r - l + 1` when "valid" is monotone (shrinking a valid window keeps it valid).
- **Two sorted arrays, opposite ends.** `i` from the left of a, `j` from the right of b; move whichever makes the condition true.
- **Same array, two sorted pointers** for "max elements within distance d": sort, then for each `r` move `l` while `a[r] - a[l] > d`.
- **Distinct count in window** with a frequency array or map, track how many keys have count > 0.

**Learn:** [USACO Guide: Two Pointers](https://usaco.guide/silver/two-pointers)

## Pitfalls
- The window must be monotone: if adding an element can make a bad window good again, two pointers is wrong, use binary search or prefix sums.
- Shrink with `while`, not `if`.
- Use long long for running sums.

## Plan
1. [ ] [1968B Prefiquence](https://codeforces.com/problemset/problem/1968/B) (900)
2. [ ] [2051D Counting Pairs](https://codeforces.com/problemset/problem/2051/D) (1200) — tags seen 2026-10-10, not blind anymore
3. [x] [2000D Right Left Wrong](https://codeforces.com/problemset/problem/2000/D) (1300)
4. [x] [2025C New Game](https://codeforces.com/problemset/problem/2025/C) (1300) — sort, window with no gap above 1 and at most k distinct values
5. [x] [2032C Trinity](https://codeforces.com/problemset/problem/2032/C) (1400) — sort, keep one stretch; for each start i the end is lower_bound(a[i] + a[i+1])
6. [x] [1982C Boring Day](https://codeforces.com/problemset/problem/1982/C) (1200) — greedy window: take a round as soon as the sum fits, shrink from the left when it overshoots

## Log

| Date | Problem | Time | Result | What went wrong / what clicked |
|---|---|---|---|---|
| 2026-10-19 | [2000D Right Left Wrong](https://codeforces.com/problemset/problem/2000/D) (1300) | 35 min | accepted, idea found alone | misread the statement: thought '.' wiped the values, it only bans the index as an endpoint, so inner pairs still get counted by an outer pair; the hint was a re-read, not an idea. Then outermost L with outermost R, prefix sums, walk inward |
| 2026-11-15 | [1982C Boring Day](https://codeforces.com/problemset/problem/1982/C) (1200) | ~37 min | accepted, idea found alone, bug fixed with vague hints | First wrote the plain greedy (reset to 0 when the sum passes r), then saw alone that the front cards can be dropped instead, which is the window. All the lost time was one bug in three forms: the sum lived in two variables (`streak` and `newStreak`) and some exit path left `streak` stale. First the too-small path, then the path where a single card is above r and the `while` ends by its condition. Keep one running sum, and for every way out of the loop ask what each variable holds. |
| 2026-11-18 | [2025C New Game](https://codeforces.com/problemset/problem/2025/C) (1300) | not recorded | accepted, idea found alone, one tiny hint | Whole idea alone: cards can be taken in any order, so sort; a game is a run of sorted values where neighbours differ by at most 1, holding at most k distinct values. Kept the run in a deque and popped from the front while front + k == back, restarting at each gap. Only bug: the outer while never moved i (infinite loop), fixed with i = j after a three-word hint. Also compiled the wrong file once and read another problem's expected output as its own. Leftovers: the deque is not needed, two indices into the sorted array give the same window; counter and unique are unused. |
| 2026-12-07 | [2032C Trinity](https://codeforces.com/problemset/problem/2032/C) (1400) | not recorded | accepted, two hints on the idea | Alone: sort, and the test that the two smallest must sum to more than the largest. Stuck on which end to change, tried a rule based on distance from the median, which fails. The turn was to look at what is kept: one unbroken stretch of the sorted array, starting anywhere. For each start i, everything from lower_bound(a[i] + a[i+1]) on is too big, so the cost is i + (n - that index). Then saw alone that picking the start fixes the end. Leftover: findMedianSorted is unused. |
