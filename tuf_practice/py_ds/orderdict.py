import sys
from collections import OrderedDict

#sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint=sys.stdout.write

# raises keyerror
od = OrderedDict([(1,'raj'),(3,'striver'),(2,'tuf'),(7,'msd')])
print(od)

if 10 in od:
    print(od[10])
else:
    print('key 10 is not in dict')
    
od[10]='messi'
print(od)
od.move_to_end(1)
print(od)
od.move_to_end(10,last=False)
print(od)
od.move_to_end(10)
print(od)
print(od.popitem())
print(od)
od.pop(7)
print(od)