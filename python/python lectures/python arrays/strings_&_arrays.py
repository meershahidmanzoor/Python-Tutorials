#------------------#array in python------------------------------------
from array import * #array importing function
arr=array('i',[1,2,3,4,5,6]) #declaration of an arrray
print(arr) #printing an array
arr.reverse() #reverse an array
print(arr) 
print(arr.buffer_info()) #address and size of an array
print(arr[1]) #accessing array elements
for i in range(5): #printing array elements one by one
  print(arr[i])
print(arr.typecode) #datatype of an array
print(len(arr)) #length of an array
for i in arr:
  print(i)

#string in python/character aray in python

string=array('u',['s','h','a','h','i','d'])
print(string)
print("--------------------------------------------------------------")
arr=array('i',[1,2,3,4,5,6])
newarray=array(arr.typecode,(a for a in arr) ) 
print(newarray)
for i in range(5):
 print(newarray[i])
from array import *
arr=array('i',[1,2,3,4,5,6,7])
print(arr)
print(len(arr))
for i in range(7):
  print(arr[i])
print(arr.buffer_info()) 
print(arr.typecode)
string=array('u',['s','h','a','h','i','d'])
for i in range(6):
  print(string[i])
from array import *
arr=array('i',[1,2,3,4,5,6,7])
newarr=array(arr.typecode,(i for i in arr))
print(newarr)
from array import *
name=array('u',['s','h','a','h','i','d'])
#print(name)
newname=array(name.typecode,(i for i in name))
print(newname)
for i in range(6):
  print(newname[i])

for i in newname: #another way to use for loop
  print(i)  



from array import * 
a=array('i',[1,2,3,4,5,6,7,8,9,10])
'''for i in a:
  print(i)'''
b=array(a.typecode,(i for i in a))
print(b)
b.reverse() #reverse of an array using reverse() function
print(b)  #reverse is stored in b and then printing b again
from array import *
arr=array('i',[1,2,3,4,5])
for i in range(5):
  print(arr[i])
arr1=array(arr.typecode,(i for i in arr)) 
for i in range(5):
  print(arr1[i])
from array import *
arr=array('i',[])
n=int(input("enter the size of an array"))
for i in range(n):
  x=int(input("enter the next element"))
  arr.append(x)
for i in range(n):
  print(arr[i])
element=int(input("enter the element you want to search")) 
for i in range(n):
  if element==arr[i]:
    print("found")
    break
else:
  print("not found") 
  #count no of elements in string using function
from numpy import *
def length(string):
  count=0
  i=0
  for i in string:
    count=count+1
  print(count)  
#string=array('u',[1,2,3,4,5,6,7])  #declaration of string array simply
string=array(['s','h','a','h','i','d'])   #declaration of string array in numpy
length(string)
print(len(string))   #using len function finding length of a string

###string methods####

def length(name):
  l=len(name)
  return l
  
name='shahid manzoor'
result=length(name)
print(result)
print(name[0:6:])            #slicing
print(name.capitalize())    #make first letter as capital
print(name.count('a'))     #occurance of  a letter in string
print(name.find('h'))      #find the position of any element in string
print(name.index('m'))     #to find the index of any element
print(name.isalnum())      #check if it is alpha -numric
print(name.isalpha())      #check if it is alphabetic
name1='shahid and 2020'
print(name1.isalnum())
name2='shahiD'
print(name2.isalpha())
print(name2.lower())    #convert sring into lower cases
print(name1.islower())    
print(name1.replace('s','w'))   #replace an element with other element
print(name1.strip())            #gives original string
print(name1.split('and'))       #split into parts
a='python'
b='language'
print(a," ",b)
c="%s %s" %(a,b)       #using %s printing string
print(c)
d=f'{a} {b}'       #f function to print string f'{}'
print(d)
e="{a} {b}".format(a=a,b=b)     #using format function
print(e)
from string import Template   #using Template function to print string
c=Template(" $a $b")    #  $ as format specifier
c.substitute(a=a,b=b)    #substitute 
print(c)
str1='java'
print(str1[::-1])     #reverse string using [::-1]
print(str1.strip())
print(str1[:2])