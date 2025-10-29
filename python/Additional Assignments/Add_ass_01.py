'''from codecs import backslashreplace_errors, namereplace_errors, xmlcharrefreplace_errors
from dataclasses import replace
from email.policy import strict


name="my name is Ståle"
print(name.encode(encoding="ascii",errors="ignore"))
print(name.encode(encoding="ascii",errors="backslashreplace"))
print(name.encode(encoding="ascii",errors="replace"))
print(name.encode(encoding="ascii",errors="xmlcharrefreplace"))
print(name.encode(encoding="ascii",errors="namereplace"))

mystring="shahid\tmanzoor"
print(mystring)
print(mystring.expandtabs(20))
print("myname is {name}".format(name="shahid"))
print("you scored {:%}".format(0.87))

string="              shahid Manzoor"
print(string.lstrip())

msg="pello"
trans=msg.maketrans('p','h')
print(msg.translate(trans))

names="shahid,sahil,umar"
x=names.rsplit(',')
print(x)
import math as m
print(m.lcm(10,15))
print(m.gcd(10,15))
class person:
    def __init__(self,name,age,work) -> None:
        self.name=name
        self.age=age
        self.work=work
    def display(self):
        print(self.name,self.age,self.work)
class employee(person):
    def __init__(self, name, age, work,salary) -> None:
        super().__init__(name, age, work)
        self.salary=salary
    def show(self):
        print(self.name,self.age,self.work,self.salary)
obj1=person("Shahid",20,"Student")
obj1.display()
obj2=employee("shahid",45,"manager",60000)
obj2.show()

class teacher:
    def __init__(self) -> None:
        self.name="metagar sir"
        self.sub="python"
    def display(self):
        print(self.name,self.sub)
class student(teacher):
    def __init__(self):
        super().__init__()
        self.sname="shahid"
        self.saddress="kashmir"
    def show(self):
        print(self.sname,self.saddress)
obj1=student()
obj1.display()
obj1.show()

class teacher:
    def __init__(self,name,sub) -> None:
        self.name=name
        self.sub=sub
    pass
class student(teacher):
    def __init__(self, name, sub,sname,saddress) -> None:
        super().__init__(name, sub)
        self.sname=sname
        self.saddress=saddress
    def show(self):
        print(self.name,self.sub)
        print(self.sname,self.saddress)
obj=student("Metagar sir","python","Shahid","kashmir")
obj.show()

class Parentclass:
    school="WIT"
    def __init__(self) -> None:
        self.name="shahid" #instance variables
    def show(self):   #instance method
        print(self.name)
    @classmethod
    def display(cls):
        print(cls.school)
    @staticmethod
    def define(name):
        print("I'm static method",name)
obj=Parentclass()
obj.show()
obj.display()
obj.define("shahid")
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(set1 & set2)
print(set1 | set2)
print(set1-set2)
print(set2-set1)
print(set1 ^ set2)
print(set1.difference(set2))
print(set1.symmetric_difference(set2))
print(set1.symmetric_difference_update(set2))
print(set1)

print(set2.symmetric_difference_update(set1))
print(set2)
mydict={1:'shahid',2:'sahil',3:'umar'}
print(mydict)
mydict.update({4:'aamir'})
print(mydict)


def display(*a):
    for i in a:
        print(i)
display(1,2,3,4,5)


# Lambada functions:
mylist=[1,2,3,4,5]
calc=map(lambda x:x*2,mylist)
print(list(calc))       

x=map(lambda x:x/2,mylist)
print(list(x))

y=map(lambda x:x>2,mylist)
print(list(y))
mylist=[1,2,3,4,5]
x=filter(lambda x:True if x>2  else False,mylist)
print(list(x))

y=filter(lambda x:True if x%2==0 else False,mylist)
print(list(y))

z=filter(lambda x:True if x<3 else False,mylist)
print(list(z))
from functools import reduce


mylist=[1,2,3,4,5]
z=reduce(lambda x,y:x+y,mylist)
print(z)

class Student:
    def display(self):
        print("Hi i am a student")
class Teacher:
    def display(self):
        print("Hi i am a teacher")
class Principal:
    def display(self):
        print("Hi i am a Principal")
obj1=Student()
obj2=Teacher()
obj3=Principal()
for i in (obj1,obj2,obj3):
    i.display()

#polymorphism with inheritence
class basicinfo:
    def __init__(self,name,address) -> None:
        self.name=name
        self.address=address
    pass
class eduinfo(basicinfo):
    def __init__(self, name, address,standard ,roll) -> None:
        super().__init__(name, address)
        self.standard=standard
        self.roll=roll
    pass
class personalinfo(eduinfo):
    def __init__(self, name, address, standard, roll,age,father) -> None:
        super().__init__(name, address, standard, roll)
        self.age=age
        self.father=father
    def display(self):
        print(self.name,self.address,self.standard,self.roll,self.age,self.father)
obj=personalinfo("Shahid","Kashmir","Btech",44,20,"Manzoor Ahmad")
obj.display()


class Tiger:
    def __init__(self,food,shelter) -> None:
        self.food=food
        self.shelter=shelter
    def display(self):
        print(self.food,self.shelter)
class Lion(Tiger):
    def __init__(self,legs,area,food,shelter) -> None:
        super().__init__(food,shelter)
        self.legs=legs
        self.area=area
    def display(self):
        super().display()
        print(self.legs,self.area)
class Bear(Lion):
    def __init__(self,power,legs,area,food,shelter) -> None:
        super().__init__(legs,area,food,shelter)
        self.power=power
    def display(self):
        super().display()
        print(self.power)
obj=Bear(500,4,"kashmir","veg+non_veg","cave")
obj2=Bear(300,4,'jammu','Animals','forest')
obj.display()
obj2.display()
for i in (obj,obj2):
    i.display()

class calculate:
    def __init__(self,a,b) -> None:
        self.a=a
        self.b=b
    def display(self):
        print(self.a,self.b)
    def __add__(self,other):
        m1=self.a+other.a
        m2=self.b+other.b
        return m1,m2
obj1=calculate(10,20)
obj2=calculate(30,40)
obj1.display()
obj2.display()
obj3=obj1.__add__(obj2)
print(obj3)



class Teacher:
    def __init__(self,name,subject) -> None:
        self.name=name
        self.subject=subject
    def display(self):
        print(self.name,self.subject)
class Student(Teacher):
    def __init__(self, name, subject,sname,saddress) -> None:
        super().__init__(name, subject)
        self.sname=sname
        self.saddress=saddress
    def display(self):
        super().display()
        print(self.sname,self.saddress)
obj1=Student("Metagar sir","python","shahid","Kashmir")
obj1.display()

class calculate:
    def display(self,a=None,b=None):
        if a==None and b==None:
            return 0
        elif a!=None and b==None:
            return a
        elif a==None and b!=None:
            return b
        else:
            return a,b
obj=calculate()
x=obj.display(10,20)
print(x)
 
from threading import Thread
from time import sleep


class First(Thread):
    def run(self):
        for i in range(5):
            print("Shahid")
            sleep(1)
class Second(Thread):
    def run(self):
        for i in range(5):
            print("Manzoor")
            sleep(1)
obj1=First()
obj2=Second()
obj1.start()
sleep(.5)
obj2.start()
obj1.join()
obj2.join()
print("Process completed")   
#Iterators:->>>>
class calc:
    def __iter__(self):
        self.num=1
        return self
    def __next__(self):
        if self.num<=10:
            value=self.num
            self.num+=1
            return value
        else:
            raise StopIteration
obj=calc()
for i in obj:
    print(i)

#Generators:->>>
def show():
    num=1
    while num<=10:
        yield num
        num=num+1
x=show()
for i in x:
    print(i)

num1=int(input("Enter the first number:->"))
num2=int(input("Enter the 2nd  number:->"))
try:
    print(num1/num2)
except ZeroDivisionError:
    print("Check 2nd input ")
finally:
    print("Process Ended")

f=open("python\python lectures\File handling\Myfile.txt",'r')
print(f.tell())
f.read(3)
print(f.tell())
f.close()'''

import pdb 
pdb.set_trace()
for i in range(5):
    print(i)


        






