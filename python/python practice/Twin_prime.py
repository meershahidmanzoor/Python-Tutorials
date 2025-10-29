n1=int(input("Enter upper bound:->"))
n2=int(input("Enter lower bound:->"))
mylist=[]
if n1==1:
    n1=n1+1
for i in range(n1,n2):
    for j in range(2,i):
        if i%j==0:
            break
    else:
        mylist.append(i)
print(mylist)
for i in range(len(mylist)):
    for j in range(i+1,len(mylist)):
        if mylist[j]-mylist[i]==2:
            print(mylist[i],mylist[j],"--->>",mylist[i]+mylist[j])
        else:
            break