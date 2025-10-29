class car:
    wheel=4    #class variable same for all objects
    def __init__(self):
        self.name='BMW'
        self.mil=10
    def update(self): #constructor
        self.name='audi'
        self.mil=15
c1=car()
c2=car()
c1.update()  #changing one object of same class
car.wheel=6   #changing class variable
print(c1.name,c1.mil,c1.wheel)
print(c2.name,c2.mil,c2.wheel)