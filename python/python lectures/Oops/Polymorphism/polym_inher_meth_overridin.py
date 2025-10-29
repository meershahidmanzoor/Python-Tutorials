#polymorsphism with inheritence and method overriding:->>>>
#1.....................................................
class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def display(self):
        print(self.name,self.marks)
class info(student):
    def __init__(self, name, marks,address,state):
        super().__init__(name, marks)
        self.address=address
        self.state=state
    def display(self):
        super().display()
        print(self.address,self.state)
class personal(info):
    def __init__(self, name, marks, address, state,fname,age):
        super().__init__(name, marks, address, state)
        self.fname=fname
        self.age=age
    def display(self):
        super().display()
        print(self.fname,self.age)
stud1=personal("kiran",87,"sopore","j&k","kumar",23)
stud1.display()
stud2=personal("harsh",99,"solapur","maharashtra","shah",20)
stud2.display()

#2..................................
class animal:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def display(self):
        print("Name=",self.name)
        print("color=",self.color)
class animal1(animal):
    def __init__(self,name,color,food,walk):
        super().__init__(name,color)
        self.food=food
        self.walk=walk
    def display(self):
        super().display()
        print("Food=",self.food,)
        print("walks on",self.walk)
class animal2(animal1):
    def __init__(self, name, color,food,walk,exist):
        super().__init__(name, color,food,walk)
        self.exist=exist
    def display(self):
        super().display()
        print("found in=",self.exist)
a1=animal2("tiger","red","meat","4 legs","forests")
a2=animal2("cow","different","grass","four legs","home")
a3=animal2("cat","several","cat food","four legs","home and outside")
a4=animal2("penguine","black & white","grass etc","two legs","snow")
for i in (a1,a2,a3,a4):
    print("==========================================")
    i.display()