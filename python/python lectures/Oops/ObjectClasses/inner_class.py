'''class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
        self.car1=self.car('bmw','1cr')
    def display(self):
        print(self.name,self.roll)
    class car:
        def __init__(self,model,price):
            self.model=model
            self.price=price
        def show(self):
            print(self.model,self.price)
stud1=student('shahid',44)
stud1.display()
print(stud1.car1.model)
print(stud1.car1.price)

stud=student.car('bmw','1cr')
stud.show()


class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        self.priz=self.prize()
    def show(self):
        print(self.name,self.marks)
    class prize:
        def __init__(self):
            self.cash=10000
            self.also='medal'
        def display(self):
            print(self.cash,self.also)
stu1=student('shahid',100)
stu1.show()
print(stu1.priz.cash)
print(stu1.priz.also)

class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def show(self):
        print(self.name,self.marks)
    class prize:
        def __init__(self,cash,also):
            self.cash=cash
            self.also=also
        def display(self):
            print(self.cash,self.also)
stu1=student('shahid',100)
stu1.show()


stu1=student.prize(10000,'certificate')
stu1.display()
print(stu1.cash)
print(stu1.also)
stu1.display()


class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
        self.lap=self.laptop()
    def show(self):
        print(self.name,self.roll)
    class laptop:
        def __init__(self):
            self.model='hp'
            self.price='50k'
            self.ram='8gb'
        def display(self):
            print(self.model)
            print(self.price)
            print(self.ram)
obj1=student('shahid',44)
obj1.show()
print(obj1.lap.model)
print(obj1.lap.price)
print(obj1.lap.ram)
obj1.lap.display()'''


class student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def show(self):
        print(self.name,self.roll)
    class laptop:
        def __init__(self,model,price,ram):
            self.model=model
            self.price=price
            self.ram=ram
        def display(self):
            print(self.model)
            print(self.price)
            print(self.ram)
obj1=student('shahid',44)
obj1.show()
obj1=student.laptop('hp','80k','8gb')
obj1.display()




