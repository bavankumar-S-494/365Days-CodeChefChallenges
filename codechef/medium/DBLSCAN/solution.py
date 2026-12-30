# cook your dish here
T = int(input())

for _ in range(T):
    N, X = map(int, input().split())
    A = list(map(int, input().split()))
    
    diff = X - sum(A)
    
    if A.count(diff) == 1:
        print("YES")
    else:
        print("NO")