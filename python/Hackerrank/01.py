mylist=[]
num=int(input("Enter number of students"))
print("Enter marks of students")
for i in range(num):
    x=int(input())
    mylist.append(x)
print(mylist)
mylist=sorted(mylist)
print(mylist)
print("length",len(mylist))
print("max element",max(mylist))
# reversed for loop
for i in reversed(range(len(mylist))):
    if mylist[i]==max(mylist):
        pass
    else:
        print(mylist[i])
        break


