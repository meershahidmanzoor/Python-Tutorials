'''class student:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,other):
        m1=self.a+other.a
        m2=self.b+other.b
        add=m1+m2
        return add

s1=student(10,20)
s2=student(30,40)
s3=s1+s2
print(s3)
class add1:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self,other):
        s1=self.a+other.a
        s2=self.b+other.b
        s3=add1(s1,s2)
        return s3
    
sum1=add1(10,20)
sum2=add1(30,40)
sum3=sum1+sum2
print(sum3.b)
class marks:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def display(self):
        print(self.a+self.b)
    def __add__(self,other):
        m1=self.a+self.b
        m2=other.a+other.b
        return m1,m2
    def __gt__(self,other):
        m1=self.a+self.b
        m2=other.a+other.b
        if m1>m2:
            return True
        else:
            return False
    def __str__(self):
        return self.a,self.b

s1=marks(10,200)
s2=marks(30,40)
s1.display()
s2.display()
if s1>s2:
    print("s1 is winner")
else:
    print("s2 is winner")
print(s1.__str__())
print(s2.__str__())

class add:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def __add__(self):
        return self.a+self.b
    def __str__(self):
        return self.a,self.b
    def __gt__(self,other):
        m1=self.a+self.b
        m2=other.a+other.b
        if m1>m2:
            return True
        else:
            return False
obj1=add(10,10)
obj2=add(20,20)
print(obj1.__add__())
print(obj2.__add__())

print(obj1.__str__())
print(obj2.__str__())

if obj1>obj2:
    print("won")
else:
    print("lost")'''

'''class marks:
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        print(self.a+self.b)
    def __add__(self,other):
        m1=self.a+other.a
        m2=self.b+other.b
        m3=marks(m1,m2)
        return m3
    def __str__(self):
        return self.a,self.b
obj=marks(10,20)
obj1=marks(20,30)
obj3=obj+obj1
print(obj3.a)
print(obj3.b)
print(obj.__str__())
print(obj1.__str__())
print(obj3.__str__())'''
'''print(obj.__add__())
print(obj1.__add__())
print(obj.__str__())
print(obj1.__str__())'''
class calc:
    def __init__(self,a,b) -> None:
        self.a=a
        self.b=b
    def sum(self):
        print(self.a+self.b)
    def __add__(self,other):
        s1=self.a+self.b
        s2=other.a+other.b
        return s1+s2
    def __str__(self):
        return self.a,self.b
obj1=calc(10,10)
obj1.sum()
obj2=calc(20,20)
obj2.sum()
obj3=obj1.__add__(obj2)
print(obj3)
print(obj1.__str__())




