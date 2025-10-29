"""
mylist=[1,2,3,4,5]
print(mylist)
temp=mylist[0]
mylist[0]=mylist[len(mylist)-1]
mylist[len(mylist)-1]=temp
print(mylist)

x=int(input("First pos:"))
y=int(input("2nd pos:"))
temp=mylist[x]
mylist[x]=mylist[y]
mylist[y]=temp
print(mylist)

print(len(mylist))
sum=0
for i in range(len(mylist)):
    sum+=1
print(sum)

z=int(input("Enter number:"))
if(z in mylist):
    print(True)

mylist=map(lambda x:x*2,mylist)
print(list(mylist))


from itertools import count
from optparse import Values

from pandas import value_counts


mylist=[[1,2],[],[3,4],[5,6],[]]
print(mylist)
newlist=[]
for i in mylist:
    if i!=[]:
        newlist.append(i)
print(mylist)
print(newlist)

keys=[1,2,3]
values=["shahid","Manzoor","Mir"]
mydict=zip(keys,values)
print(dict(mydict))

from enum import unique
from itertools import count


nums=[1,1,2,2,3,3,5]
nums=set(nums)
print(list(nums),"\n",len(nums))

mystring="Shahid Manzoor Mir Zaloora"
newstring=mystring.replace("Zaloora","Sopore")
print(newstring)



mytuple=(6,4,2,7,8,2,3,1)
newlist=list(mytuple)
newlist=sorted(newlist)
print(newlist)

for i in range(5):
        for j in range(i):
            print("*",end="")
        print()
for j in range(5,-1,-1):
    for k in range(j):
        print("*",end="")
    print()
def mutate_string(string, position, character):  
    return string[:position]+character+string[position+1:]
if __name__ == '__main__':
    s = input()
    i, c = input().split()
    s_new = mutate_string(s, int(i), c)
    print(s_new)"""
from ast import Str

sum=0
string="abcd a bcd bc"
for i in string:
    if i=="bcd":
        sum+=1
print(sum)