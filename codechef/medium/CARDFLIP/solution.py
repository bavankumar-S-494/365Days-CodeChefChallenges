# cook your dish here
import sys

it = map(int, sys.stdin.buffer.read().split())
out = []

for _ in range(next(it)):
    n = next(it)
    du = []
    dv = []
    total_max = 0
    total_front = 0
    
    for _ in range(n):
        a = next(it)
        b = next(it)
        total_front += a
        if a > b:
            du.append(a - b)
            total_max += a
        else:
            dv.append(b - a)
            total_max += b
            
    u, v = len(du), len(dv)
    if u == 0:
        out.append(str(total_front))
    else:
        loss = 0
        if u > v + 1:
            du.sort()
            loss = sum(du[: u - v - 1])
        elif v > u:
            dv.sort()
            loss = sum(dv[: v - u])
        out.append(str(total_max - loss))
        
sys.stdout.write("\n".join(out) + "\n")