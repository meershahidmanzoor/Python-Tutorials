import numpy as np
'''
6 4
5 3
'''
a=np.array([[6,4],[5,3]])
a.sort(axis=0)
#axis:->   1 for columns and 0 for row sorting
print(a)

b=np.array([3,1,2])
c=b.argsort()
print(c)

names=[]
snames=[]
x=np.lexsort((snames,names))
print(x)
for i in x:
    print(names[i]+'\t'+snames[i])