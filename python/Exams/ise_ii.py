#method overriding,inheritence and polymorphism
class animal:
    def move(self):
        print("Animals usually move with four legs")
    def eat(self):
        print("Animals eat grass,meat,plants etc")
class dog(animal):
    def __init__(self,name):
        self.name=name
        print("Name=",self.name)
    def move(self):
        print("Dog also moves using four legs")
    def eat(self):
        print("Dog eats meat")
class cow(animal):
    def __init__(self,name):
        self.name=name
        print("Name=",self.name)
    def move(self):
        print("cow also moves using four legs")
    def eat(self):
        print("Dog eats grass")       
obj1=animal()
obj1.eat()
obj1.move()
obj2=dog("DOG")
obj2.move()
obj2.eat()
obj3=cow("COW")
obj3.move()
obj3.eat()

#inheritence
class animal:
    def name(self):
        print("Cow,dog etc")
    def move(self):
        print("Animals usually move with four legs")
    def eat(self):
        print("Animals eat grass,meat,plants etc")
class dog(animal):
    def name1(self):
        print("Name=dog")
    def move1(self):
        print("Dog also moves using four legs")
    def eat1(self):
        print("Dog eats meat")
class cow(dog):
    def name2(self):
        print("Name=Cow")
    def move2(self):
        print("cow also moves using four legs")
    def eat2(self):
        print("cow eats grass")
obj=cow()
obj.name()
obj.move()
obj.eat()


obj.name1()
obj.move1()
obj.eat1()

obj.name2()
obj.move2()
obj.eat2()