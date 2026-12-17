import sys

def solve():
    data = sys.stdin.buffer.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    res = []
    for _ in range(t):
        n = int(data[idx]); k = int(data[idx+1]); idx += 2
        b = n - k
        if b == 1:
            res.append("-1")
            continue
        
        blocksA = (b + 1) // 2  # number of '0' blocks
        blocksB = b // 2        # number of '1' blocks
        target0 = (n + 1) // 2  # total '0's desired
        target1 = n // 2        # total '1's desired
        extra0 = target0 - blocksA
        extra1 = target1 - blocksB
        
        lengths = [1] * b
        if b % 2 == 1:
            last0, last1 = b - 1, b - 2
        else:
            last1, last0 = b - 1, b - 2
        lengths[last0] += extra0
        lengths[last1] += extra1
        
        parts = []
        c = '0'
        for length in lengths:
            parts.append(c * length)
            c = '1' if c == '0' else '0'
        res.append(''.join(parts))
    
    sys.stdout.write('\n'.join(res) + '\n')

solve()