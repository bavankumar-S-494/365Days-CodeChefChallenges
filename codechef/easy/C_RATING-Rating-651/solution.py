# cook your dish here
T = int(input())

for _ in range(T):
    X, Y = map(int, input().split())
    
    diff = Y - X
    ans = (diff + 7) // 8
    
    print(ans)