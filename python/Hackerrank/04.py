x=int(input("Enter the number of sublists:->"))
y=int(input("Enter the number of members for each sublist:->"))
temp=[]
mylist=[]
for i in range(x):
    #mylist.append([input(),int(input())])
    temp.clear()
    a=input("Enter the name:")
    b=int(input("Enter the marks:"))
    temp.extend([a,b])
    print(temp)
    mylist.append(list(temp))
print(mylist)
mylist.sort()
print(mylist)
marks=[]
names=[]
for i in mylist:
    names.append(i[0])
    marks.append(i[1])
print(marks)
print(names)
mydict=dict(zip(marks,names))
print(dict(mydict))
#2nd lowest
x=marks[1]
print(mydict.get(x))