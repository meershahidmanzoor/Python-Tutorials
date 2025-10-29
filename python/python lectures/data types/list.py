from audioop import reverse


print("-----------------------------no.list-----------------------------",end="")
mylist=[23,45,12,35,67,43,78,97,63,11,35]
mylist.append(77)
print(mylist)
mylist.append([77,44,66])
print(mylist)
mylist.extend([66,12,13])
print(mylist)
mylist.insert(1,4444)
print(mylist)
print(mylist)
mylist.append('shahid')
print(mylist)
mylist.extend(['mir','meer'])
print(mylist)
mylist.insert(2,'shahahahahah')
print(mylist)
print(mylist.pop())
print(mylist.pop())
print(mylist.pop())
print(len(mylist))
print("---------------names list------------------------")

names=['shahid','umar','sahil','aadil','zahid','rishabh','wahid']
print(names)
names.append('tahir')
print(names)
names.append(['ishfaq','younus'])
print(names)
names.extend(['meer','talib'])
print(names)
names.insert(0,'gashu')
print(names)
names.remove('gashu')
print(names)
names.remove('meer')
print(names)
print(names.pop())
print(names.pop())
print(names.pop())
print("------------------mixed list------------------------------")
list=[1,2,3,'shahid','mir']
print(list)
list.append('zaloora')
list.append([1,1,1])
print(list)
list.extend([33,33,33])
print(list)
list.append([1,2,3,4])
print(list)
list.insert(3,786)
print(list)
list.insert(1,'java')
print(list)
list.remove('shahid')
print(list)
list.append([4,4,4,4,])
print(list)
list.extend([4,4,4,4,4])
print(list)
list.remove('java')
print(list)
print(list.pop())
list.reverse()
print(list)
print(len(list))

print("\n-----slicing")

nums=[1,2,3,4,5,6,7,8,9,10]
print(nums[2:])
print(nums[::-1])#reverse
print(nums[1:-4:])
print(nums[3:-2:])
nums.reverse()
print(nums)
a=[44,55,66,77,77,77]
a.reverse()
print(a)
print(len(a))
print(max(a))
print(min(a))
print(a.count(77))

b=[1,2,3,3,4,5,5,6,7,7,7,7,8,10]
print(b.count(7))
c=a+b
print(c)
s=['abc','123','xyz']
h=[1,2,3,4]
print(s+h)
print(h*3)

print(h.index(2))
print(s.index('abc'))
print(s)

xyz=[22,12,34,56,76]
xyz.sort()
print(xyz)

xyz.clear()
print(xyz)

list1=[12,34,212,45,78]
list1.sort()
print(list1)
z=list1.pop()
print(z)
list1.clear()
print(list1)

nums=[1,2,5,76,24,89,75,43,12,32,45]
nums.sort()   #sort
print(nums)
print(nums[-2])  #2nd largest element 
nums.remove(2)  #remove element
print(nums)
nums.append(2)  
print(nums)
nums.insert(1,2)  #insert element to list at particular position
print(nums)
print(nums.pop())
print(nums.pop())    #to remove one random element from list
print(nums.count(2))  #to check occurance of an element
print(nums.index(75))   #checkinf index of an element
nums.extend([44,26])  #to add several elements to the lit
print(nums)
nums.append([1,2,3,4,5])  #add another list into list
print(nums)


