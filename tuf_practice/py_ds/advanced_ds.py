import sys,math

# sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint = sys.stdout.write
# x = input().split()
# fprint(f"Input: {x}\n")

from collections import deque

dq = deque([2,3,1])
dq.append(5)
print(dq)