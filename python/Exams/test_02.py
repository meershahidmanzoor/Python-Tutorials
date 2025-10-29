'''class vehicle:
    def __init__(self,name,model,price,color):
        self.name=name
        self.model=model
        self.price=price
        self.color=color
    pass
class car(vehicle):
    def __init__(self, name, model, price, color):
        super().__init__(name, model, price, color)
    def display(self):
        print(self.name,self.model,self.price,self.color)
class bike(vehicle):
    def __init__(self, name, model, price, color):
        super().__init__(name, model, price, color)
    def show(self):
        print(self.name,self.model,self.price,self.color)
class bus(vehicle):
    def __init__(self, name, model, price, color):
        super().__init__(name, model, price, color)
    def show1(self):
        print(self.name,self.model,self.price,self.color)
obj1=car("Maruti",2009,"4L","blue")
obj1.display()
obj2=bike("KTM",2010,"1L","red")
obj2.show()
obj2=bus("Bus",2006,"3L","White")
obj2.show1()
class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    pass
class student1(student):
    def __init__(self, name, roll,address,school):
        super().__init__(name, roll)
        self.address=address
        self.school=school
    def display(self):
        print(self.name,self.roll,self.address,self.school)
class student2(student1):
    def __init__(self, name, roll, address, school):
        super().__init__(name, roll, address, school)
    def display(self):
        print(self.name,self.roll,self.address,self.school)

obj=student1("Shahid",44,"Zaloora","Wit")
obj1=student2("sahil",22,"Zaloora","nit")

for i in (obj,obj1):
    i.display'''

        
        