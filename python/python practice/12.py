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