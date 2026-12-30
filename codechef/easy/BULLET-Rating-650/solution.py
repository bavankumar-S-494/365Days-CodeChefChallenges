# cook your dish here
T = int(input())

for _ in range(T):
    X, Y, Z = map(int, input().split())
    
    time = Y // X
    
    wait_time = max(0, Z - time)
    
    print(wait_time)