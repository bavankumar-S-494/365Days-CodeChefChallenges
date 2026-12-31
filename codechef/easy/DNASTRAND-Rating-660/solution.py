# cook your dish here
import sys

def solve():
    input = sys.stdin.read
    data = input().split()
    
    if not data:
        return
    
    T = int(data[0])
    idx = 1
    
    translation_table = str.maketrans("ATCG", "TAGC")
    
    results = []
    for _ in range(T):
        N = int(data[idx])
        S = data[idx + 1]
        idx += 2
        
        complement = S.translate(translation_table)
        results.append(complement)
        
    print('\n'.join(results))
    
if __name__ == '__main__':
    solve()