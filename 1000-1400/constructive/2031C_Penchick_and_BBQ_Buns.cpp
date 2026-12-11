/*
C. Penchick and BBQ Buns   (Codeforces Round 987 (Div. 2), rated ~1300)
https://codeforces.com/contest/2031/problem/C

time limit per test: 2 seconds
memory limit per test: 256 megabytes

Penchick loves two things: square numbers and Hong Kong-style BBQ buns! For
his birthday, Kohane wants to combine them with a gift: n BBQ buns arranged
from left to right. There are 10^6 available fillings of BBQ buns, numbered
from 1 to 10^6. To ensure that Penchick would love this gift, Kohane has a
few goals:

  - No filling is used exactly once; that is, each filling must either not
    appear at all or appear at least twice.
  - For any two buns i and j that have the same filling, the distance
    between them, which is |i - j|, must be a perfect square.

Help Kohane find a valid way to choose the filling of the buns, or determine
if it is impossible to satisfy her goals! If there are multiple solutions,
print any of them.

Input:
The first line contains the number of test cases t (1 <= t <= 2 * 10^5).
The only line of each test case contains a single integer n
(1 <= n <= 2 * 10^5) — the number of BBQ buns.
It is guaranteed that the sum of n over all test cases does not exceed
2 * 10^5.

Output:
For each test case, if no valid choice of fillings exists, output -1.
Otherwise, output n integers, where the i-th integer represents the filling
of the i-th BBQ bun. If there are multiple solutions, print any of them.

Example
Input:
2
3
12

Output:
-1
1 2 3 6 10 2 7 6 10 1 7 3

Note:
In the first test case, the choice of fillings "1 1 1" is not allowed
because buns 1 and 3 have the same filling, but are distance 2 apart, which
is not a perfect square. The choice of fillings "1 1 2" is also not allowed
as filling 2 is only used once.

In the second test case, the solution is valid because no filling is used
exactly once, and any two buns with the same filling are spaced at a perfect
square distance apart. For example, buns 1 and 10 both have filling 1 and
are spaced at a distance of 9 = 3^2. Similarly, buns 5 and 9 both have
filling 10 and are spaced at a distance of 4 = 2^2.

(Statement written from memory: verify the samples on the site.)
*/
// how to compile g++ -std=gnu++17 -O2 2031C_Penchick_and_BBQ_Buns.cpp -o main && ./main
#include <iostream>
#include <vector>
#include <algorithm>
#include <string>
#include <map>
#include <unordered_map>
#include <set>
#include <queue>
#include <stack>
#include <deque>
#include <cmath>
#include <numeric>
#include <cstring>
using namespace std;

using ll = long long;
using pii = pair<int,int>;
using pll = pair<long long,long long>;

#define all(x) (x).begin(), (x).end()
#define sz(x) (int)(x).size()

const ll INF = (ll)1e18;
const int MOD = 1e9 + 7;


// n = 1 - 1 
// n = 2 - 1 1 
// n = 3 - does not exist
// n = 4 - 1 1 2 2
// n = 5 - 1 1 2 2 5

// what if n is odd? distance between i 
// n = 7 - 1 1 2 2 5 6 6

int main() {
    ios::sync_with_stdio(false);  // disconnect c++ streams and C stdio
    cin.tie(nullptr); // disable autoflush of cout

    int t = 1;
    cin >> t;          // comment this if single test case
    while (t--) {
        int n; cin >> n;
		if (n == 1) {
			cout << "1\n";
		}
		else if (n == 2) {
			cout << "1 1\n";
		}
		else if (n == 3) {
			cout << "-1\n";
		}
		if(n < 4) continue;

		if (n%2 == 0) {
			for (int i = 1; i <= n / 2; i++) {
				cout << i << " " << i << " ";
			}
			cout << "\n";
			continue;
		}

		cout << "-1\n";
    }
    return 0;
}
