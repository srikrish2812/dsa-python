import sys

#sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint = sys.stdout.write

from collections import namedtuple
# these are immutable and ordered

'''Tuples'''
val1 = (1,4,5)
val2 = (4,1,5)
val3 = (3,[3,6,7])
a, (b,c,d) = val3
print(val1==val2)
print(val3[1][2])
print(a,b,c,d)
# changing a,b,c,d doesnt change val3
a,b,c,d = 5,6,7,8
print(val3)


'''NamedTuple'''
Point = namedtuple('Point',['x','y'])
p = Point(7,9)
print(p)
print(p.x)
print(p.y)
print(p[0])
print(p[1])

NestedPoints = namedtuple('NestedPoints',['x','y'])
np = NestedPoints(2,Point(6,7))
print(np.x)
print(np.y)
print(np.y.x)
print(np.y.y)



class Pair:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        
val =Pair(1,2)
print(val.x, val.y)
val.x=3
val.y=4
print(val.x, val.y)