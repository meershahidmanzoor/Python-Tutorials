#Questin-no:1
'''mylist=[3,4,5,6]
mylist2=[]
for i in range(len(mylist)):
    if i==0:
        mylist2.append(mylist[len(mylist)-1])
    elif i==len(mylist)-1:
        mylist2.append(mylist[0])
    else:
       mylist2.append(mylist[i])
print(mylist)
print(mylist2)

#Questin-no:2
mylist=[1,2,3,4,5,6]
print(mylist)
x=int(input("Enter first position:->"))
y=int(input("Enter 2nd position:->"))
temp=mylist[x]
mylist[x]=mylist[y]
mylist[y]=temp
print(mylist)
#Questin-no:2
mylist=[1,2,3,4,5,6]
x=int(input("Enter your element in search:->"))
if x in mylist:
    print("yes")
else:
    print("No")
#Questin-no:3
mylist=[1,2,3,4,5,6]
mylist.reverse()
print(mylist)
#Questin-no:4
mylist=[1,2,3,4,5,6]
mylist2=mylist.copy()
print(mylist2)
print(mylist)

#Questin-no:5
mylist=[1,2,3,4,5,6,2,6,3,1,2,4]
print(mylist)
x=int(input("Enter any element:->"))
count=0
for i in mylist:
    if i==x:
        count=count+1
    else:
        pass
print(count)

#Questin-no:5
mylist=[1,2,3,4,5,6,2,6,3,1,2,4]
print(sum(mylist))

#Questin-no:6
mylist=[1,-2,-4,5,6,-9]
for i in mylist:
    if i<0:
        print(i)
    else:
        pass

#Questin-no:6
mylist=[1,2,2,3,4,5,6,5,7,6,9,7]
mylist2=[]
for i in mylist:
    if i in mylist2:
        pass
    else:
        mylist2.append(i)
print(mylist2)

#Question no:7
mytuple=(7,3,6,2,5,9)
print(len(mytuple))
print(sorted(mytuple))
mylist=sorted(mytuple)
k=int(input("Enter the number of min & max:->"))
newlist=mylist[:k]+mylist[-k:]
print(tuple(newlist))'''




