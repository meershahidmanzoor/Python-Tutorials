import numpy as np
a=np.arange(1,11)
#                    [1 2 3 4 5 6 7 8 9,10] 
#                     | | | | | | | | | |
#indices              0 1 2 3 4 5 6 7 8 9 
print(a[0:10:4])
#indices:->
#start--->>stop-->>steps

#2D arrays---------------->>>>>>>>>><<<<<<<<<<<<<----------------
''' 
                                1  2  3                                                                    
                                4  5  6   
                                7  8  9 
                                10 11 12           '''

b=np.array([[1,2,3],[4,5,6],[7,8,9],[10,11,12]])
print(b[1,...])
#Advaced Indexing-->>>
print(b[[0,0,3],[0,2,0]])
#F-->columm wise
#C-->row wise
for i in np.nditer(b,order='c'):
    print(i)

