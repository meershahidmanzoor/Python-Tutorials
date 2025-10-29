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
    for j in range(i+1,n):
        if arr[i]>arr[j]:
            temp=arr[i]
            arr[i]=arr[j]
            arr[j]=temp
print("sorted array:->")
for i in arr:
    print(i)


