from numpy import *
arr=[]
n=int(input("Enter the size of an array:->"))

for i in range(n):
    x=int(input("enter the next of an array:"))
    arr.append(x)
element=int(input("Enter the element you want to search:->"))
flag=0
for i in arr:
    if i==element:
        flag=1
        break
if flag==1:
    print("found")
else:
    print("not found")