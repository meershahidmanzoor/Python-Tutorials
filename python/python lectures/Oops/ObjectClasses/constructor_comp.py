'''class person:
    def __init__(self):
        self.name='kareem'
        self.age='23'
    def update(self):
        self.age=12
        self.name='kabir'
    def display(self):
        print(self.name,self.age)
    


son=person()
father=person()
son.update()
son.display()
father.display()
print(son.name)
print(son.age)
print(father.age)
print(father.name)'''


#compare object attributes,use of class,consructing class variable & updating an object of same class:->>
class status:
    def __init__(self):
        self.roll=44
        self.name='shahid'
        self.result='pass'
    def update(self):
        self.name='aaqib'
        self.roll=55
        self.result='fail'
    def display(self):
        print(self.name,self.roll,self.result)
    def compare(self,other):
        if self.name==other.name and self.roll==other.roll and self.result==other.result:
            return True
        else:
            return False
obj1=status()
obj2=status()
obj1.display()
obj2.update()
obj2.display()
if obj1.compare(obj2):
    print("they are same")
else:
    print("they are different")


