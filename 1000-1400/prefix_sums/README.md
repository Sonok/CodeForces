# Prefix sums / difference arrays

Status: in progress (5 solved)

## What it is
Precompute running totals so any range query is O(1). Difference arrays do the reverse: many range updates, then one pass to read values.

## Patterns and formulas
- **Prefix sum, 1-indexed.** `pre[0] = 0; pre[i] = pre[i-1] + a[i]`. Sum of `[l, r]` = `pre[r] - pre[l-1]`.
- **Prefix count of a property.** Same thing with 0/1 values: count of even numbers in `[l, r]`, count of letter c in `s[l..r]` (26 prefix arrays).
- **Difference array.** To add v on `[l, r]`: `d[l] += v; d[r+1] -= v`. Then prefix-sum d to get the final array.
- **Subarrays with sum = k.** Walk i, keep `map[pre]` counts; answer += `map[pre[i] - k]`; then `map[pre[i]]++`.
- **Prefix xor** works the same as prefix sum because xor is its own inverse.
- **2D prefix sum.** `P[i][j] = a[i][j] + P[i-1][j] + P[i][j-1] - P[i-1][j-1]`. Rectangle sum uses the same inclusion-exclusion.
- **Prefix max / min** for "best to the left of i" and suffix arrays for "best to the right of i".

**Learn:** [USACO Guide: Prefix Sums](https://usaco.guide/silver/prefix-sums)

## Pitfalls
- Use long long. 2e5 elements times 1e9 overflows int.
- Off by one at `l-1` when 0-indexed. Just 1-index the prefix array always.
- Difference array needs size n+2.

## Plan
1. [x] [1945C Left and Right Houses](https://codeforces.com/problemset/problem/1945/C) (1200)
2. [x] [1922C Closest Cities](https://codeforces.com/problemset/problem/1922/C) (1300) — one running cost going right, one going left, answer by subtraction
3. [x] [1996C Sort](https://codeforces.com/problemset/problem/1996/C) (1300)
4. [x] [2033D Kousuke's Assignment](https://codeforces.com/problemset/problem/2033/D) (1300) — repeated prefix sum, greedy cut at the first repeat
5. [x] [2014D Robert Hood and Mrs Hood](https://codeforces.com/problemset/problem/2014/D) (1400, difference array)

## Log

| Date | Problem | Time | Result | What went wrong / what clicked |
|---|---|---|---|---|
| 2026-10-09 | 1996C Sort | ~75 min | accepted, with hints | Took a while to see that positions inside the range don't matter, only the 26 letter counts (multiset). Then 26 prefix arrays. Bugs: built the prefix by writing only the current letter's row, so other rows dropped to 0 (must carry all 26 forward every step); treated 1-based l,r as 0-based; divided per letter instead of once at the end. Felt ~100-200 above current level, good difficulty. |
| 2026-10-11 | 1945C Left and Right Houses | not recorded | accepted, no hints on the idea | Got the whole algorithm alone: running zero count on the left, total minus that on the right, check every cut, keep the nearest to n/2. Three typos cost the rest: right side had n-i houses instead of n-i-1, best was seeded from a char instead of the first valid cut, and n/2 was integer division. Check the first candidate and the boundary counts by hand on a 3-house case. |
| 2026-11-16 | [2033D Kousuke's Assignment](https://codeforces.com/problemset/problem/2033/D) (1300) | 38 min | accepted, idea found alone, no hints | Clean solo solve, only C++ syntax questions (looping a map). Sum of a segment is 0 exactly when the prefix sum repeats, so walk right, keep the prefix sums seen since the last cut in a map, and cut as soon as one repeats (or the sum since the cut is 0). Clearing the map at each cut keeps segments from overlapping. Used long long for the prefix. Small leftovers: the a[i-1] == 0 test is already covered by the repeat test, a set is enough instead of a counting map, and the code is in main instead of solve(). |
| 2026-11-17 | [2014D Robert Hood and Mrs Hood](https://codeforces.com/problemset/problem/2014/D) (1400) | not recorded | accepted, with about ten hints | First idea counted only jobs whose end falls inside the visit, which drops jobs that start inside it or cover it whole. Then went to interval-scheduling greedy (earliest finish first), but nothing is being chosen here, only counted. The turn was counting misses: a job misses the visit if it ended before the first day or starts after the last day, and no job is in both groups. Believed for a while that building the counts is O(n^2); it is one +1 per job per array, then one running sum over the days. Then used the one-day formula (begin[i] - finish[i-1]) for a d-day visit, and i + d for the last day instead of i + d - 1. Final: hits(i) = begin[i+d-1] - finish[i-1] for i in 1..n-d+1. Lessons: when the question is 'how many overlap', flip it to 'how many miss'; an interval often matters only through its two endpoints; write down the first and last day of the window for d = 1 and d = 2 before coding. Leftover: jobs is sized n, not k, so n - k empty (0,0) jobs get counted; they cancel in the subtraction, which is luck. |
| 2026-12-07 | [1922C Closest Cities](https://codeforces.com/problemset/problem/1922/C) (1300) | not recorded | accepted, idea found alone, one nudge on indexing | First wrote the walk for each query (costs right, but O(n) per query and the cities were read 1-indexed into a 0-indexed array). After a nudge to compare the numbering, fixed the indexing and moved alone to two arrays: prefix[i] is the cost of walking from city 0 to i, suffix[i] the cost from the last city down to i, each step costing 1 if the next city is the closest and the gap otherwise. A query is prefix[j] - prefix[i] going right, suffix[j] - suffix[i] going left. Also asked how to declare a 2d vector: type, then name, then (count, copy of a row). |
