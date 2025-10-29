#print array elements of columns only
from numpy import *
arr=array([[1,2,3],[4,5,6],[7,8,9]])
print(arr)
print(arr[...,0])
print(arr[...,1])
print(arr[...,2])

#array elements of odd rows and even columns
print(arr[::2,1::2])

#amin and amax of 0 and 1 axis
#row-->>0
#columns-->>1
print(amin(arr,0))
print(amax(arr,0))

print(amin(arr,1))
print(amax(arr,1))

#delete row or column 
#row-->>0
#columns-->>1
arr=delete(arr,0,0)
print(arr)

