import numpy as np
N=int(input())
y=[]
for i in range(N*N):
    x=int(input())
    y.append(x)
y=np.reshape(y,(N,N))
y=np.transpose(y)
nums=[]
flag=1
for i in range(N):
    for j in range(N):
        if y[i][j]>y[i][j]:
            flag=0
        else:
            flag=1
    if flag==1:
        nums.append(i)
print(N,end="")
for i in nums:
    print(",",end="")
    print(i,end="")
    
    