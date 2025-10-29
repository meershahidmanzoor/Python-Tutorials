from numpy import *
arr=[]
n=int(input("Enter the size of an array:->"))
for i in range(n):
    x=int(input("Enter the next element:->"))
    arr.append(x)
print("Entered elements of an array are:-")
for i in arr:
    print(i)
low=arr[0]
high=arr[n-1]
print("low=",low)
print("high=",high)
element=int(input("Enter the element you wanna search:->"))
found=0
while low<=high:
    mid=int((low+high)/2)
    if element<arr[mid]:
        high=mid-1
    elif element>arr[mid]:
        low=mid+1
    else:
        found=1
        y=mid
        break
if found==1:
    print("found at ",y)
else:
    print("not found")