import sys,math

# sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint = sys.stdout.write
# x = input().split()
# fprint(f"Input: {x}\n")

# used in bfs, dfs, stack, queue
from collections import deque

dq = deque([2,3,1])
dq.append(5) # deque([2, 3, 1, 5])
print(dq)

dq.appendleft(7) # deque([7, 2, 3, 1, 5])
print(dq)

# .pop() also outputs the integer being thrown out
print(dq.pop()) # deque([7, 2, 3, 1])
print(dq) 

print(dq.popleft()) # deque([2, 3, 1])
print(dq)


dq.extend([10,19,"abc"])
print(dq)

dq.extendleft([89,79])
print(dq)

dq.rotate(2)
print(dq)

dq.rotate(-1)
print(dq)
print(len(dq))