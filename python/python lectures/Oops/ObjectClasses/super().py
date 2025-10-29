#MRO-----METHOD
'''class A:
    def __init__(self):
        print("class A")
class B: 
    def __init__(self):
        print("class B")
    
class C(A,B): #multiple class
    def __init__(self):
        super().__init__()
        print("class C")
obj=C()

class A:
    def __init__(self):
        print("class A data")
        
class B(A): 
    def __init__(self):
        super().__init__()
        print("class B data")
obj=B()

class father:
    def __init__(self):
        self.name='kiran patil'
        self.age=40
        self.work='Govt. Employee'
    def display(self):
        print(self.name,self.age,self.work)

class son(father):
    def __init__(self):
        super().__init__()
        self.name1='Ravi'
        self.age1=20
        self.work1='Student'
    def show(self):
         print(self.name1,self.age1,self.work1)
obj=son()
obj.display()
obj.show()

class teacher:
    def __init__(self):
        self.name='sandesh sir'
        self.sub='graphics'
        self.age=40
    def display(self):
        print(self.name,self.sub,self.age)
class student(teacher):
    def __init__(self):
        super().__init__()
        self.name1='kumar'
        self.age1=20
        self.div='A'
    def show(self):
        print(self.name1,self.age1,self.div)
obj=student()
obj.display()
obj.show()



#using attributes of parent class in child class
class person:
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    pass
class info(person):
    def __init__(self, name, age, place):
        super().__init__(name, age, place)
    def display(self):
        print(self.name,self.age,self.place)
obj=info("shahid",40,'srinagar')
obj.display()

class teacher:
    def __init__(self,name,sub):
        self.name=name
        self.sub=sub
    pass
class info(teacher):
    def __init__(self,name,sub,year,sem):
        teacher.__init__(self,name,sub)
        self.year=year
        self.sem=sem
    def display(self):
        print(self.name,"was teaching us ",self.sub,"in",self.year,"in",self.sem,"semester")
obj=info('kiran sir','maths',2020,'second')
obj.display()

class parent:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    pass
class son(parent):
    def __init__(self,name,age,name1,age1):
        parent.__init__(self,name,age)
        self.name1=name1
        self.age1=age1
    def display(self):
        print(self.name,"is father whose age is",self.age,"while",self.name1,"is son whose age is",self.age1)
obj=son('Manzoor Ahmad',40,'Shahid',20)
obj.display()'''
class company:
    def __init__(self,name,address):
        self.name=name
        self.address=address
    pass
class employee(company):
    def __init__(self,name1,address1,name,address):
        company.__init__(self,name,address)
        self.name1=name1
        self.address1=address1
    def display(self):
        print(self.name1,"who lives in",self.address1,"works in",self.name,"located in",self.address)
obj=employee('kiran','mumbai','google','usa')
obj.display()

        







   






    