import sys

'''
sys is a faster way to take input and write output
the bottom two lines are for reading 
from a .txt file and writing to a .txt file
if you comment them then you can give input in terminal
''' 
# sys.stdin = open('input.txt', 'r')
# sys.stdout = open('output.txt', 'w')

input = sys.stdin.readline
print = sys.stdout.write

my_int = int(input())
print("Input: "+str(my_int)+"\n")
op_str = str(my_int)
while my_int!=1:
    if my_int%2==1:
        my_int = my_int*3 + 1
        op_str+=" " + str(my_int)
    else:
        my_int = my_int//2
        op_str+= " "+str(my_int)
        
print(op_str)
