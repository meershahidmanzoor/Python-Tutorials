from numpy import *
arr1=array([1,2,3,4])
arr2=array([1,2,3,4])
z=[]
for i,j in zip(arr1,arr2):
    k=i+j
    z.append(k)
print(array(z))

num=90
print(deg2rad(num))
print(rad2deg(pi/2))
print(arccos(1))
x=10
y=20
z=30
print(lcm.reduce([x,y,z]))
print(gcd.reduce([x,y,z]))
arr=array([1,2,3,4])
print(cumsum(arr),cumproduct(arr))
print(log(arr),log2(arr),log10(arr))
print(log(10))


    

            