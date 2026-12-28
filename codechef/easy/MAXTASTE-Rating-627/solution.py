# cook your dish here
T = int(input())

for _ in range(T):
    a, b, c, d = map(int, input().split())
    
    total = max(a, b) + max(c, d)
    print(total)