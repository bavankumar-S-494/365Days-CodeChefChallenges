# ABSTWIN

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

### Abstain to Win

A classroom of $N$ students, numbered from $1$ to $N$, is holding an election to choose the class monitor.

Each student $i$ casts one vote for student $A_i$ ($A_i \neq i$). The winner is the student who receives the most votes.

A student is called *generous* if they would be the **unique** winner of the election had they abstained from voting (that is, if their vote for $A_i$ were removed while all other $N - 1$ votes remained unchanged, they would have strictly more votes than every other student).

Count the number of generous students.

### Input Format
- The first line of input will contain a single integer $T$, denoting the number of test cases.
- Each test case consists of two lines of input.
- The first line of each test case contains a single integer $N$ — the number of students.
- The second line contains $N$ space-separated integers $A_1, A_2, \ldots, A_N$ — student $i$ votes for student $A_i$.
### Output Format

For each test case, output on a new line a single integer — the number of generous students.

### Constraints
- $1 \leq T \leq 10^5$
- $2 \leq N \leq 2 \cdot 10^5$
- $1 \leq A_i \leq N$
- $A_i \neq i$
- The sum of $N$ over all test cases does not exceed $2 \cdot 10^5$.
### Sample 1:
Input
Output
```
4
2
2 1
3
2 1 1
5
3 1 2 1 2
4
2 3 4 1

```
```
2
1
1
0

```
### Explanation:

 **Test case 1:** Each student receives $1$ vote. If student $1$ abstains, student $2$ drops to $0$ votes, so student $1$ wins uniquely with $1$ vote. By symmetry, student $2$ is also generous.

 **Test case 2:** The vote counts are $[2, 1, 0]$. Only student $1$ can win uniquely after abstaining.

 **Test case 3:** The vote counts are $[2, 2, 1, 0, 0]$. If student $1$ abstains, student $3$ drops to $0$, leaving students $1$ and $2$ tied at $2$ votes (not a unique winner). If student $2$ abstains, student $1$ drops to $1$, so student $2$ wins uniquely with $2$ votes.

 **Test case 4:** All four students receive $1$ vote. Whoever abstains, at least two other students remain tied at $1$ vote.

## Solution

**Language:** Python  
**Runtime:** 0.09 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T15:14:07.945Z  

```py
# cook your dish here
import sys

it = map(int, sys.stdin.buffer.read().split())
out = []

for _ in range(next(it)):
    n = next(it)
    a = [next(it) - 1 for _ in range(n)]
    cnt = [0] * n
    for x in a:
        cnt[x] += 1
    m = max(cnt)
    top = [i for i, c in enumerate(cnt) if c == m]
    if len(top) == 2:
        u, v = top
        out.append(str((a[u] == v) + (a[v] == u)))
    else:
        out.append("1" if len(top) == 1 else "0")
        
sys.stdout.write("\n".join(out) + "\n")
```

---

[View on CodeChef](https://www.codechef.com/problems/ABSTWIN)