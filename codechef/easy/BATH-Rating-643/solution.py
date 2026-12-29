# cook your dish here
T = int(input())

for _ in range(T):
    X, Y = map(int, input().split())
    
    total = 2 * Y
    people = X // total
    
    print(people)