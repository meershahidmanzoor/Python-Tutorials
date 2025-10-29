"""from array import *
arr=array('i',[1,2,3,4,5])
print(arr)
arr2=array(arr.typecode,(i for i in arr))
print(arr2)
print(arr.append(6))
print(arr)
print(arr.count(5))
print(arr.extend([7,8,9]),arr)
print(arr.index(5))
print(arr.insert(5,9))
print(arr)
print(arr.pop(9))
print(arr)
arr.remove(7)
print(arr)


mystr=array('u',['s','h','a','h','i','d'])
print(mystr)
mystr2=array(mystr.typecode,(i for i in mystr))
print(mystr2)"""

myname='SHAHID IS MY NAME.'
print(myname)
print(myname.capitalize())
print(myname.casefold())
x=myname.center(50)
print(x)
print(myname.count('H'))
name='rahul'
print(name.encode())
print(myname.endswith('.'))
print(myname.expandtabs(20))
print(myname.find('H'))
mystring="my name is {name},my age1 is {age}"
print(mystring.format(name='shahid',age=20))
info='shahid'
print(info.isalnum())
print(info.isalpha())
print(info.isupper())
print(info.isascii())
print(info.isspace())
print(info.isdigit())
print(info.isidentifier())
print(info.replace('d','D'))
print(info.split('a'))

