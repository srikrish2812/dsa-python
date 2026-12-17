import sys

sys.stdin = open('input.txt', 'r')
sys.stdout = open('output.txt', 'w')

input = sys.stdin.readline
print = sys.stdout.write

my_int = int(input())
op_str = str(my_int)
while my_int!=1:
    if my_int%2==1:
        my_int = my_int*3 + 1
        op_str+=" " + str(my_int)
    else:
        my_int = my_int//2
        op_str+= " "+str(my_int)
        
print(op_str)
