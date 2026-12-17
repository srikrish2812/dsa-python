import sys

def main():
    data = sys.stdin.buffer.read().split()
    idx = 0
    t = int(data[idx]); idx += 1
    out = []
    for _ in range(t):
        n = int(data[idx]); idx += 1
        w = data[idx:idx+n]
        idx += n
        w = list(map(int, w))
        
        if n & 1:
            out.append("NO")
            continue
        
        A = min(w[0::2])
        B = max(w[1::2])
        
        out.append("YES" if A - B >= 2 else "NO")
    
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()