'''mylist=[5,1,3,9,10]
mylist.sort()
print(mylist)
mylist.append(11)
print(mylist)
print(mylist.extend([12,13,14,1]))
print(mylist)
print(mylist.index(9))
print(max(mylist),min(mylist))
print(len(mylist))
nums=(1,2,3)
print(list(nums))
nums1=[1,2,3]
print(mylist.count(1))
mylist.insert(7,15)
print(mylist)
mylist.reverse()
print(mylist)
print(mylist.pop())
mylist.remove(15)
print(mylist)
list2=mylist.copy()
print(list2)
from functools import reduce
nums=[1,2,3,4,5,6,7]
a=filter(lambda x:x%2==0,nums)
print(list(a))
b=map(lambda x:x+2,nums)
print(list(b))
c=reduce(lambda x,y:x+y,nums)
print(c)'''
#---------------------------------------------------------------------------#
'''x = [1, 2, 3, 4, 5]
y = [6, 7, 8, 9, 10]
z = x+y
print(z)
s = map(lambda x: x*x, x)
print(list(s))
for i in x, y:
    print(i)
mylist = ["shahid", "manzoor", " ", "mir"]
t=filter(lambda x:x!=" ",mylist)
print(list(t))
q=map(lambda x:x*2,mylist)
print(list(q))
from functools import reduce
nums=[1,2,3,4,5,6]
d=reduce(lambda x,y:x+y,nums)
print(d)
nums=[5,10,15,20,25,50,20]
for i in  range(len(nums)-1):
    if nums[i]==20:
        nums.remove(20)
print(nums)

nums=[5,10,15,20,25,50,20]
for i in  range(len(nums)):
    if nums[i]==20:
        f=nums.index(20)
        nums.remove(20)
        nums.insert(f,200)
        break
print(nums)
n=int(input("Enter no.of items:->"))
mylist=[]
for i in range(n):
    x=int(input("enter item:-"))
    mylist.append(x)
print(mylist)
item=int(input("Enter number:->"))
for i in range(n):
    if item==mylist[i]:
        print("yes found",mylist[i])
        break
else:
    print("not found")
x=[2,3,15,15,3,1]
x.reverse()
y=x.copy()
x.reverse()
flag=0
for i in range(len(x)):
    if x[i]==y[i]:
        flag=1
    else:
        flag=0
if flag==1:
    print("Yes")
else:
    print("no")'''

