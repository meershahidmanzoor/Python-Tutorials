from  numpy import *
import numpy
arr=array([1,2,3,4,5,6,])
arr1=arr.reshape(2,3)
print(arr1)
x=len(arr1)
for i in range(2):
    for j in range(3):
        if i==0 and j==0:
            pass
        elif i==1 and j==0:
            pass
        else:
            print(arr1[i][j])

z=[1,2,3,4]
print(array(z))
q=array([3,4,5,6,])


print(intersect1d(z,q))
print(union1d(z,q))
q=q.astype('float64')
print(q)

        

    