# cook your dish here
T = int(input())

for _ in range(T):
    X, Y, Z = map(int, input().split())
    
    time = X * Y
    breaks = (X - 1) // 3
    
    time += breaks * Z
    print(time)