# 1000 -> 1400

Goal: 1400 by 2026-12-31. Rating at restart (2026-09-30): ~1150.
Problem count goal: 200 solved on Codeforces (per profile, not file count). **Progress: 128 / 200** as of 2026-12-07 (includes A-C of Round 1138).
`../0-1000/` is the archive. It got me to 1000+, it stays jumbled, we don't look at it.

## How this works
- One timed problem a day. A new problem lands in `inbox/` with no topic given, so I solve it
  blind like in a contest. After it's solved it moves to the folder of the skill it tested,
  named `<contest><letter>_<Name>.cpp`, statement in a comment on top.
- Each skill folder has a README: what the skill is, the patterns and formulas, the
  pitfalls, a plan of problems in order, and a log of what I solved and what went wrong.
- After each problem, log it in the skill README and in the table below, and nudge that skill's row in the estimates table.
- The skill with the most misses or slowest times becomes the next study block.
- A skill is done when I solve a 1400 of that type in under 30 minutes without hints.

Problems are from 2024 and later only (contest id 1917+). Older problems are under-rated by today's
standards, so they don't count. Ratings listed are approximate.

## Skill estimates

Rough rating per skill, updated after every solve. "Solo" means the idea was found without hints.
Rows with three or more problems are fair estimates; the rest are a first guess, not a verdict.
Overall rating 1108 after 12 contests (last rated round 2026-11-27; peak 1155).

| Skill | Solved | Est. | Confidence | Evidence |
|---|---|---|---|---|
| [greedy](greedy/) | 7 | ~1200 | low | 1200 and 1000 with hints at 50-60 min, two 1300s with heavy help, a 1200 solo with no hints, a 1400 with four hints, a 1200 observation problem with four hints. Finds the greedy direction alone, needs help when a choice must be postponed |
| [prefix_sums](prefix_sums/) | 5 | ~1300 | medium | 1300 with hints in 75 min, 1200 solo first try, 1300 solo with no hints in 38 min, 1400 needed about ten hints, 1300 prefix and suffix idea solo with one nudge on indexing. Solid at 1300, not yet at 1400 |
| [number_theory](number_theory/) | 7 | ~1250 | medium | 1200 solo (residue pairs), 1200 with a direction hint (reverse processing), 1300 idea solo in ~55 min with hints only on a floating-point bug, 1400 counting problem with five small hints, 1200 divisor brute force solo with nudges on three slips, 1400 counting problem solo with no idea hints, 1200 digit-sum problem solo |
| [binary_search](binary_search/) | 3 | ~1150 | low | 1100 solo, idea immediate, lost the rest to double vs long long; 1400 idea solo with hints on bugs; 1200 idea solo (lower_bound on sorted positions), three vague hints on slips |
| [graphs](graphs/) | 2 | ~1200 | low | 1200 BFS with vague hints; 1400 permutation-cycle problem where the cost formula came alone after two nudges (draw the cycle, try one swap), code written alone |
| [dsu](dsu/) | 1 | ~1050 | low | 1100 with hints, needed the cycle-decomposition idea |
| [bitmasks](bitmasks/) | 1 | ~1050 | low | 1100 with hints, picked AND where OR was needed |
| [two_pointers](two_pointers/) | 4 | ~1300 | medium | 1300 in 35 min (only block was a misread), 1200 window idea solo in ~37 min with vague hints on a bug, 1300 window solo with one tiny hint, 1400 with two hints on the idea (sort and the boundary test were solo) |
| [constructive](constructive/) | 2 | ~1200 | low | 1100 solo, construction found fast, missed the n=2 edge case; 1400 bitwise construction where the general case came alone and the power-of-two edge cases needed about five nudges |
| [dp](dp/) | 3 | ~1250 | low | one 1200 with several hints, then a 1300 fully solo in about 33 min (track the max and the min state), then a 1300 where the O(n^2) dp came alone and one hint turned it into O(n) |
| [trees](trees/) | 0 | ? | none | |
| [strings](strings/) | 1 | ~1050 | low | 1100 with a hint (local recount around a point update), 40-50 min |
| [games](games/) | 0 | ? | none | |

Pattern across all of it (2026-11-26, 35 problems logged since the restart, 34 solved): ideas at 1200-1300 now
usually come solo or after one nudge, and the code follows quickly. At 1400 the block is the key
observation, or trusting it: believing a greedy is safe, seeing that a swap splits a cycle, spotting
which terms of a dp leave the inner loop. Drawing a small case by hand is what unlocks those. Slips
still cost time on most problems: off-by-ones, wrong index, operator precedence, a missing brace,
arguments in the wrong order. Most solves still have no time recorded.

## Where to find problems
- [Codeforces problemset filtered 1000–1400](https://codeforces.com/problemset?tags=1000-1400) — sort by contest id descending and only take 1917+.
- [Div 3 and Div 4 contest list](https://codeforces.com/contests/page/1) — virtual-participate a 2024+ round when you want a timed set.
- [Codeforces problem ratings by tag](https://codeforces.com/problemset?tags=greedy,1000-1400) — swap the tag for the skill you're on.

## Helpers
- `claude` agents in `../.claude/agents/`: `coach` gives graded hints without the answer,
  `stress-test` brute-forces my solution on random inputs and finds a failing case.
- Compile: `g++ -std=gnu++17 -O2 X.cpp -o main && ./main` (no `bits/stdc++.h` on Mac clang).

## Contest log

| Date | Problem | Rating | Skill | Time | Result | One-line lesson |
|---|---|---|---|---|---|---|
| 2026-09-30 | [1921D Very Different Array](https://codeforces.com/problemset/problem/1921/D) | 1200 | greedy | 60+ min | solved with hints | per-element greedy steals; sort both, try every split k with prefix sums |
| 2026-10-01 | [1921C Sending Messages](https://codeforces.com/problemset/problem/1921/C) | 1000 | greedy | 50+ min | accepted with hints | algorithm fast, lost 40 min to misreading start time, int overflow, then float precision |
| 2026-10-09 | [1996C Sort](https://codeforces.com/problemset/problem/1996/C) | 1300 | prefix_sums | ~75 min | accepted with hints | range only matters as a multiset of letters; 26 prefix-count arrays, carry every row forward each step |
| 2026-10-10 | [1931D Divisible Pairs](https://codeforces.com/problemset/problem/1931/D) | 1200 | number_theory | not recorded | accepted | reduce each element to its residue pair, then count partners with a map in one pass |
| 2026-10-11 | [1945C Left and Right Houses](https://codeforces.com/problemset/problem/1945/C) | 1200 | prefix_sums | not recorded | accepted, idea found alone | algorithm right first try; three small slips (off-by-one on the right count, seeding best from a char, integer n/2) |
| 2026-10-12 | [1948C Arrow Path](https://codeforces.com/problemset/problem/1948/C) | 1200 | graphs | not recorded | accepted with vague hints | BFS where one second is one edge; a backward search must reverse the move rule, not just the start cell |
| 2026-10-12 | [2008D Sakurako's Hobby](https://codeforces.com/problemset/problem/2008/D) | 1100 | dsu | not recorded | accepted with hints | permutation = disjoint cycles (in = out = 1); per-set data lives at the DSU root, never walk the parent chain to collect it |
| 2026-10-14 | [1971E Find the Car](https://codeforces.com/problemset/problem/1971/E) | 1100 | binary_search | not recorded | accepted, idea found alone | overflow means promote to `long long` (`1LL * x * y`), never switch to `double`; floor of an exact integer in double truncates to n-1 |
| 2026-10-14 | [1932C LR-remainders](https://codeforces.com/problemset/problem/1932/C) | 1200 | number_theory | not recorded | accepted with hints | cannot divide mod a composite m; when removals are the obstacle, process the operations in reverse so they become insertions |
| 2026-10-14 | [1991B AND Reconstruction](https://codeforces.com/problemset/problem/1991/B) | 1100 | bitmasks | not recorded | accepted with hints | "must contain all bits of both" is OR, not AND; build the candidate, then verify it by recomputing b directly |
| 2026-10-16 | [2036C Anya and 1100](https://codeforces.com/problemset/problem/2036/C) | 1100 | strings | 40-50 min | accepted with a hint | a point update only changes the windows that contain it; subtract those before the write, add them after, answer from a running count |
| 2026-10-18 | [2037C Superultra's Favorite Permutation](https://codeforces.com/problemset/problem/2037/C) | 1100 | constructive | not recorded | accepted, idea found alone | split by parity, one odd+even seam summing to a composite; test the smallest n by hand (1+2=3 is prime) before special-casing it |
| 2026-10-19 | [2000D Right Left Wrong](https://codeforces.com/problemset/problem/2000/D) | 1300 | two_pointers | 35 min | accepted, statement hint only | the only block was reading: '.' bans an index as an endpoint, it does not zero the value, so nested pairs count twice; when a sample looks impossible, re-read what the operation forbids before looking for a trick |
| 2026-11-13 | [1955C Inhabitant of the Deep Sea](https://codeforces.com/problemset/problem/1955/C) | 1300 | greedy | ~87 min | accepted with 4 hints | growing special cases mean you are simulating something that should be counted; when two processes never touch each other, only their totals matter, so give each end its own budget and handle the single ship where they meet |
| 2026-11-14 | [1987C Basil's Garden](https://codeforces.com/problemset/problem/1987/C) | 1200 | dp | ~1 hour | accepted with several hints | don't branch on starting values that change during the process; find the two things that can limit the answer (own height, neighbour's finish + 1) and take the max |
| 2026-11-14 | [2022B Kar Salesman](https://codeforces.com/problemset/problem/2022/B) | 1300 | greedy | ~45 min | accepted after seeing the solution | when choices are unrestricted and the numbers are too big to construct anything, list every lower bound, check their max against all samples, and bet on it; keep integer math integer |
| 2026-11-14 | [2009E Klee's SUPER DUPER LARGE Array!!!](https://codeforces.com/problemset/problem/2009/E) | 1400 | binary_search | ~73 min | accepted, idea alone, bugs with hints | n = 1e9 means no array can exist, use the closed-form sum; a binary search needs a test that flips somewhere in the range, and a decided direction for each outcome |
| 2026-11-15 | [1982C Boring Day](https://codeforces.com/problemset/problem/1982/C) | 1200 | two_pointers | ~37 min | accepted, idea alone, bug with vague hints | when the greedy resets, ask if you can drop from the front instead; keep the window sum in one variable, a second copy goes stale on some exit path |
| 2026-11-15 | [1976B Increase/Decrease/Copy](https://codeforces.com/problemset/problem/1976/B) | 1200 | greedy | not recorded (under ~75 min) | accepted, idea found alone, no hints | split the cost into parts that don't interact: fixing each a[i] is forced, so the only choice is where the copy comes from, and passing through the target on the way costs nothing extra |
| 2026-11-15 | [1999E Triple Operations](https://codeforces.com/problemset/problem/1999/E) | 1300 | number_theory | ~55 min | accepted, idea alone, 1 WA, hints on a float bug | never count digits with `log`: floor(log(81)/log(3)) can be 3 on the judge and 4 at home; count with an integer loop, and group numbers by digit count instead of looping over every one |
| 2026-11-16 | [2033D Kousuke's Assignment](https://codeforces.com/problemset/problem/2033/D) | 1300 | prefix_sums | 38 min | accepted, idea found alone, no hints | a zero-sum segment is a repeated prefix sum; cut at the first repeat and forget everything before the cut, since the earliest finish leaves the most room |
| 2026-11-17 | [2014D Robert Hood and Mrs Hood](https://codeforces.com/problemset/problem/2014/D) | 1400 | prefix_sums | not recorded | accepted with many hints | to count intervals that overlap a window, count the ones that miss it: ended before it starts, or start after it ends; each is a prefix count over one endpoint, so hits = started by the last day - ended before the first day |
| 2026-11-17 | [1974C Beautiful Triple Pairs](https://codeforces.com/problemset/problem/1974/C) | 1400 | number_theory (counting) | not recorded | accepted with 5 small hints, first submit | 'differ in exactly one position' splits into one case per position; in each case group by the two positions that must match, then count pairs with different values inside a group (seen * value as you go) |
| 2026-11-18 | [1985E Secret Box](https://codeforces.com/problemset/problem/1985/E) | 1200 | number_theory | not recorded | accepted, idea found alone, nudges on 3 slips | fix two sides and the third is forced (k / (i*j)), so two loops are enough; a length-a piece fits in length-x in x - a + 1 places, not x - a; reread a condition letter by letter (y for j) |
| 2026-11-18 | [2025C New Game](https://codeforces.com/problemset/problem/2025/C) | 1300 | two_pointers | not recorded | accepted, idea found alone, 1 tiny hint | order in the deck does not matter, so sort; the answer is the longest window of the sorted array with no gap above 1 and at most k distinct values; every while loop needs its variable to move (forgot i = j) |
| 2026-11-19 | [1989C Two Movies](https://codeforces.com/problemset/problem/1989/C) | 1400 | greedy | 60+ min | accepted with 4 hints | when a greedy has no good tie-break, do not break the tie yet: settle every forced choice first, count the ties, and hand them out at the end one at a time (+1 to the smaller, -1 to the larger) |
| 2026-11-19 | [2009D Satyam and Counting](https://codeforces.com/problemset/problem/2009/D) | 1400 | number_theory (counting) | not recorded | accepted, idea found alone, no idea hints (1 WA from submitting the wrong file) | y is only 0 or 1, so a right angle has two shapes: a vertical pair plus any third point, or the point with both diagonal neighbours on the other line; use the tight constraint instead of general slopes |
| 2026-11-20 | [1975C Chamo and Mocha's Array](https://codeforces.com/problemset/problem/1975/C) | 1200 | greedy (observation) | not recorded | accepted with 4 hints | do not trust a pattern read off a sorted sample: break it with a small ugly input first; when an operation is confusing, tabulate what it does on the smallest inputs (2 keeps the min, 3 keeps the middle) |
| 2026-11-20 | [1984C1 Magnitude (Easy Version)](https://codeforces.com/problemset/problem/1984/C1) | 1300 | dp | ~33 min | accepted, fully solo, no hints | when abs can flip a very negative value into a big one, the best future can come from the worst present, so carry both the largest and the smallest reachable value forward |
| 2026-11-21 | [2050C Uninteresting Number](https://codeforces.com/problemset/problem/2050/C) | 1200 | number_theory | not recorded | accepted | divisible by 9 means digit sum divisible by 9; only 2 -> 4 (+2) and 3 -> 9 (+6) change the sum, so try every count of each; residues repeat after 9 steps, so each loop could stop at 8 |
| 2026-11-23 | [2005B2 The Strict Teacher (Hard Version)](https://codeforces.com/problemset/problem/2005/B2) | 1200 | binary_search | not recorded | accepted, idea found alone, 3 vague hints on slips | lower_bound gives the first teacher at or after the query, so the pair around David is b[i-1] and b[i]; size an array by what you read into it (q, not n); check a formula by hand on the sample before trusting it (gap 3 gives 1, so diff / 2, not (diff + 1) / 2) |
| 2026-11-23 | [1945D Seraphim the Owl](https://codeforces.com/problemset/problem/1945/D) | 1300 | dp | not recorded | accepted, dp found alone, 1 hint for the speed-up | when a dp's inner loop is a min over j, sort the terms into i-only and j-only; the i part leaves the min and the j part (swap[j] - prefix[j]) becomes a running minimum, O(n^2) to O(n) |
| 2026-11-25 | [2033C Sakurako's Field Trip](https://codeforces.com/problemset/problem/2033/C) | 1400 | greedy | not recorded (two days) | not solved, retired after many hints and the full solution; not submitted | the pair structure and the greedy shape came alone; the block was the decision rule (compare pair i with the settled pair outside it, not the undecided pair inside) and trusting the greedy: a choice is safe when it takes nothing away from later choices, here because only same-way vs opposite-way matters between neighbouring pairs |
| 2026-11-25 | [2035C Alya and Permutation](https://codeforces.com/problemset/problem/2035/C) | 1400 | constructive | not recorded | accepted, general case found alone, about 5 nudges on the edge cases | only the last few positions matter, put everything else in any order; `&` binds looser than `==`, so write `(n & (n-1)) == 0`; the special n (a power of two, a power of two plus one) need their own tail, and a checker that replays the output beats diff when any answer is accepted |
| 2026-11-26 | [2033E Sakurako, Kosuke, and the Permutation](https://codeforces.com/problemset/problem/2033/E) | 1400 | graphs (permutation cycles) | not recorded | accepted, 3 small hints on the idea, 2 nudges on C++ slips | follow i -> p_i and a permutation falls apart into circles; a swap inside a circle is two positions trading arrows, which snips off a piece, so a circle of length L costs (L - 1) / 2; when stuck on a permutation, draw the arrows for a sample |
| 2026-12-07 | [2032C Trinity](https://codeforces.com/problemset/problem/2032/C) | 1400 | two_pointers | not recorded | accepted, 2 hints on the idea | sort, then only smallest two vs largest matters; think about the block you keep, not the ends you change: it is one stretch of the sorted array and can start anywhere (not around the median), so try every start i and lower_bound(a[i] + a[i+1]) gives its end |
| 2026-12-07 | [1922C Closest Cities](https://codeforces.com/problemset/problem/1922/C) | 1300 | prefix_sums | not recorded | accepted, idea found alone, 1 nudge on indexing | walking each query step by step has the right costs but is O(n) per query; the cost of a step depends only on the step, so add them up once left to right and once right to left and answer with a subtraction; queries are 1-indexed, the array is not |
| 2026-12-10 | [2031C Penchick and BBQ Buns](https://codeforces.com/problemset/problem/2031/C) | 1300 | constructive | not recorded (two sessions) | not solved, retired after about 7 hints; solution not seen, not submitted | even n and the need for a three-of-a-kind with square distances came alone; the block was fitting the rest of the buns around it. Write the smallest cases by hand first |
