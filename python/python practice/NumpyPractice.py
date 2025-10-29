#Numpy version:->
import numpy as np
from numpy import *
#Get current version of numpy:->
version=np.__version__
print(version)
#Configuration of Numpy
configuration=np.show_config()
print(configuration)
#Get help on add function
#print(help(np.add))

#Check all elements are non zero or not
arr1=np.array([1,2,3,4,5])
print(np.all(arr1))

#Check any element is non zero or not
arr2=np.array([0,0,0,0,0,1])
print(np.any(arr2))

#Check all elements are finite or not
arr3=np.array([1,2,3,4,5,np.nan,np.inf])
print(np.isfinite(arr3))

#Check any element is infinity or not
arr4=np.array([1,2,3,4,5,np.inf,np.nan])
print(np.isinf(arr4))
#Check any element is non numeric 
print(np.isnan(arr4))

#Check any element is complex,real,scaler
arr5=np.array([1+1j,3+0j,5+7j])
print(np.iscomplex(arr5))
print(np.isreal(arr5))
print(np.isscalar(arr5))

arr6=np.array([1,2,3,4])
arr7=np.array([5,3,6,9])
comp=arr6==arr7
print(comp.all())

#============================================
print("Comparison->>>>>>>")
print(np.array_equal(arr6,arr7))
print(np.greater(arr7,arr6).all())
print(np.equal(arr6,arr7).all())
print(np.less(arr6,arr7).all())
print(np.greater_equal(arr6,arr7).all())
print(np.less_equal(arr6,arr7).all())
print(np.not_equal(arr6,arr7).all())

#Memory occupied by an array:->>
print("Memory occupied by arr6",arr6.size*arr6.itemsize,"bytes")

#create array of ones,zeroes,fives:->
arr8=np.ones((2,2),dtype=int)
print(arr8)

arr9=np.zeros((2,3),dtype=int)
print(arr9)

arr10=np.ones((2,3),dtype=int)*5
print(arr10)

#create arrays in given range:->>
arr11=np.arange(2,11,2)
print(arr11)
arr12=np.arange(1,11)
print(arr12)

#Identity Matrix of any order:->
matrix1=np.identity(3,dtype=int)
print(matrix1)

#Random number and arrays:->
x=random.random()
print(x)

#Random arrays:->
r1=random.randint(1,100,5)
print(r1)
r2=random.randint(1,100,5)
print(r2)

#Generate array of normal distribution values:->
arr13=np.random.normal(0,1,20)
print(arr13)

#Generate array in between given range:->
arr14=np.arange(10,21)
print(arr14[1:-1])

arr15=np.array([[1,2,3],[4,5,6],[7,8,9]])
matrix2=matrix(arr15)
print(matrix2)

#Creating matrix and iterating over it:-
matrix3=np.array(arange(1,11)).reshape(2,5)
for x in np.nditer(matrix3):
    print(x,end="\n")
print(matrix3)

#Array of elements between limits with equal differences:->
arr16=np.linspace(1,10,6)
print(arr16)

#Changing sign of elements:->
arr17=np.arange(1,20)
print(arr17)
arr17[(arr17>=10) & (arr17<=15)]*=-1
print(arr17)

#Random values for array
arr18=np.random.randint(0,10,5)
print(arr18)