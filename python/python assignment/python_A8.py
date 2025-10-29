#program no:01
'''class employee:
    def __init__(self,name,address,age):
        self.name=name
        self.address=address
        self.age=age
    def display(self):
        print("name:",self.name)
        print("address:",self.address)
        print("age:",self.age)
emp=employee('sameer','mumbai',30)
emp.display()'''

#program no:02
'''class student:
    def __init__(self, name, address, age):
        self.name = name
        self.address = address
        self.age = age

    def display(self):
        pass


class student1(student):
    def __init__(self, name, address, age, name1, address1, age1):
        super().__init__(name, address, age)
        self.name1 = name1
        self.address1 = address1
        self.age1 = age1

    def show(self):
        print("name:",self.name1,"address:", self.address1,"age:", self.age1)
        print("name:",self.name,"address:", self.address,"age:", self.age)


stu = student1('shahid','kashmir',20,'sahil','jammu',21)
stu.show()'''

#program no:->03
class time:
    def __init__(self,hr,min,sec):
        self.hr=hr
        self.min=min
        self.sec=sec
    def display(self):
        print("time:",self.hr,":",self.min,":",self.sec)
    def __add__(self,other):
        a=self.hr+other.hr
        b=self.min+other.min
        c=self.sec+other.sec
        d=time(a,b,c)
        return d
t1=time(2,30,45)
t2=time(4,20,10)
t1.display()
t2.display()
t3=t1+t2
print("final sum:",t3.hr,":",t3.min,":",t3.sec)