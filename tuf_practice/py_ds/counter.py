import sys

#sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint = sys.stdout.write

from collections import Counter

arr = Counter([1,3,2,2,2,3,3,4])
print(arr[2]) # 3

# if thre is cclas between two then it prefers the order in whicch
# the elements are there in the list
print(arr.most_common())

print(list(arr.elements()))

arr.update([7,3])
print(list(arr.elements()))

arr.subtract([3,7,10])
print(list(arr.elements()))

# +,-,&
c1 = Counter([1,3,2,2,2,3,3,4])
c2 = Counter([3,3,1,4,5])
c3 = c1-c2
c4 = c2-c1
print(list(c3.elements()))
print(list(c4.elements()))

c5 = c1+c2
c6=c2+c1
print(list(c5.elements()))
print(list(c6.elements()))

c7 = c1&c2
c8=c2&c1
print(list(c7.elements()))
print(list(c8.elements()))

c9 = c1|c2
c10=c2|c1
print(list(c9.elements()))
print(list(c10.elements()))