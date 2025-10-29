'''class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print(self.name,self.roll)
class info(student):
    def __init__(self,name,roll,address,school):
        super().__init__(name,roll)
        self.address=address
        self.school=school
    def display(self):
        super().display()
        print(self.address,self.school)
s1=info("Shahid",44,"zaloora","wit")
s2=info("Sahil",23,"srinagar","Pnb")
myobjects=[s1,s2]
for i in myobjects:
    i.display()

class student:
    def display(self):
        print("Hello i'm parent class")
class stud1(student):
    def display(self):
        super().display()
        print("I'm first child class")
class stud2(stud1):
    def display(self):
        super().display()
        print("i'm 2nd child class")
s1=stud2()
s2=stud1()
s2.display()
s1.display()'''
class person:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def show(self):
        print("My name is",self.name)
        print("My roll no is",self.roll) 
    class student:#inner class
        def __init__(self,address):
            self.address=address
        def display(self):
            print("My address is",self.address)
class man(person):
    def __init__(self, name, roll,div):
       super().__init__(name, roll)
       self.div=div
    def show1(self):
        print("My name is",self.name)
        print("My roll no is",self.roll) 
        print("My division is",self.div)


p1=person("Shahid",44)
p1.show()
p2=person.student("Zaloora")
p2.display()
p3=man("Suhail",76,"C")
p3.show1()