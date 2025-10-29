class cow:
    def info(self):
        print("============")
        print("Name:Cow")
        print("pet animal")       
class tiger:
    def info(self):
        print("============")
        print("Name:tiger")
        print("wild animal")
class sheep:
    def info(self):
        print("============")
        print("Name:sheep")
        print("pet animal")
class cat:
    def info(self):
        print("============")
        print("Name:cat")
        print("both pet and wild")
obj1=cow()
obj2=tiger()
obj3=sheep()
obj4=cat()
for animal in (obj1,obj2,obj3,obj4):
    animal.info()