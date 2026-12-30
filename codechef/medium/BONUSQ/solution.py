# cook your dish here
import sys

it = iter(sys.stdin.read().split())
out = []

for _ in range(int(next(it))):
    N, M, K = int(next(it)), int(next(it)), int(next(it))
    base = 0
    gain = [0] * M
    for _ in range(N):
        s = next(it)
        score = s.count("1")
        if score >= K:
            base += 1
        elif score == K - 1:
            for j, ch in enumerate(s):
                if ch == "0":
                    gain[j] += 1
                    
    out.append(str(base + max(gain)))

sys.stdout.write("\n".join(out) + "\n")
            
            
    
    