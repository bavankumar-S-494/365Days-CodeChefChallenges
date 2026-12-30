# cook your dish here
T = int(input())

for _ in range(T):
    X = int(input())
    
    remainder = X % 3
    
    if remainder == 0:
        print("Normal")
    elif remainder == 1:
        print("Huge")
    else:
        print("Small")