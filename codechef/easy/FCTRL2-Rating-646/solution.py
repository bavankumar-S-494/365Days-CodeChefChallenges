# cook your dish here
T = int(input())

for _ in range(T):
    N, M = map(int, input().split())
    
    left_shoes = max(0, N-M)
    total = N + left_shoes
    
    print(total)