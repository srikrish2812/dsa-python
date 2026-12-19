import sys, math

input = sys.stdin.readline
fprint= sys.stdout.write
# x = input().split()
# fprint(f"Input: {x}\n")


arr = [-1,5,-6,7,4]
print(sorted(arr, key=lambda x: abs(x)))
print(arr)
arr.sort()
print(arr)

fruits = ['apple','pineapple','kiwi']
print(sorted(fruits,key=len, reverse=True))

# min/max/sum/prod/len/any/all/count
print(max([-1,-15,6,7,10],key=lambda x: abs(x)))
print(sum([1,2,3,4],start=5))
print(math.prod([1,2,4]))
print(any([True, False,False]))
print(all([True, True, False]))

print(len([1,2,3]))
print([1,6,1,7].count(1))
print("hello".count('l'))

# enumerate
arr = [1,5,6,7,4]
print(list(enumerate(arr)))
print(list(enumerate(arr,1)))
for idx,val in enumerate(arr):
    print(f"Index = {idx} Value = {val}")

# reversed
print(list(reversed(arr)))
print("hello"[::-1])

#range
print(list(range(2,15,3)))