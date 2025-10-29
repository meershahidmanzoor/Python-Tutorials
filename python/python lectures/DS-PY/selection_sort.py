from numpy import *
arr=[]
n=int(input("Enter the size of an array:-"))
for i in range(n):
    x=int(input("Enter the next element:->"))
    arr.append(x)
print("Elements of an array are:-")
for i in arr:
    print(i)
for i in range(n):
    minpos=i
    for j in range(i,n):
        if arr[j]<arr[minpos]:
            minpos=j
    arr[i],arr[minpos]=arr[minpos],arr[i]
print("sorted array:-")
for i in range(n):
    print(arr[i])



