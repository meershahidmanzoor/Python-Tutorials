#find the smallest and largest element from list
list=[]
n=int(input('enter the no. of elements for a list'))
i=0
while i<=n-1:
    x=int(input("enter next element"))
    list.append(x)
    i=i+1
print(list)
list.sort()
print(list[0])
print(list[n-1])

#append one list to another list:->
list1=[1,2,3,4,5]
list2=[]
for i in list1:
    list2.append(i)
print("list1=",list1)
print("list 2=",list2)

#merge two dictionaries in python
dict1={1:'python',2:'java',3:'js'}
dict2={4:'c++',5:'c',6:'cobra'}
dict2.update(dict1)
print(dict2)


    
