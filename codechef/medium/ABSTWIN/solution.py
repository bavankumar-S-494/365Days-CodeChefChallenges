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