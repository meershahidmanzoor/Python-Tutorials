'''from abc import ABC,abstractmethod
class computer(ABC):
    @abstractmethod
    def show(self):
        pass
class laptop(computer):
    def show(self):
        print("it is a sub-class of computer")
lap=laptop()
class laptop1(computer):
     def show(self):
        lap.show()
        print("it is a 2-sub-class of computer")
lap1=laptop1()
lap1.show()
class machine:
    def display(self,lap):
        print("it is a separate class")
        lap.show()
m1=machine()
m1.display(lap)'''
from abc import ABC,abstractmethod
class computer(ABC):
    @abstractmethod
    def show(self):
        pass
class laptop(computer):
    def show(self):
        print("child class-laptop of computer")
lap=laptop()
lap.show()
class desktop(computer):
    def show(self):
         print("child class-desktop of computer")
des=desktop()
des.show()

