import sys

#sys.stdin = open('input.txt','r')
sys.stdout = open('output.txt','w')
input = sys.stdin.readline
fprint = sys.stdout.write

from collections import defaultdict

# doesnt raise keyerror if key not present
dd = defaultdict(int) # default value=0
dd['a']=1
print(dd['a'])
dd[1]='abc'
print(dd[1])
dd[2]=2
print(dd[2])
dd['ab']='b'
print(dd['ab'])
dd['123']=[1,2,3]
print(dd['123'])
#dd[[1,5,6]]='cad' # list is unhashable
print(dd)

ddl = defaultdict(list)
ddl['raj']=[1,2,3]
print(ddl)
ddl['raj'].append(4)
print(ddl)