# multi threadng is a process to make cpu/processsor to execute two funtions/threads at a time simultaneously
'''from threading import *   #------import threading module
from time import sleep    #import sleep from thread
class hello(Thread):  #----------ist thread
    def run(self):
        for i in range(5):
            print("hello")
            sleep(1)
class hi(Thread):
    def run(self):
        for i in range(5):
            print("hi")
            sleep(1)
obj1=hello()
obj2=hi()
obj1.start() #--------using start() from ist thread
sleep(0.2)
obj2.start()   
obj1.join()
obj2.join()
print("closed")

from threading import *
from time import sleep
class info1(Thread):
    def run(self):
        for i in range(5):
            print("shahid")
            sleep(1)
class info2(Thread):
    def run(self):
        for i in range(5):
            print("Manzoor")
            sleep(1)
obj1=info1()
obj2=info2()
obj1.start()
sleep(0.5)
obj2.start()
obj1.join()
obj2.join()
print("process completed")
from time import sleep
from threading import *

class name1(Thread):
    def run(self):
        for i in range(5):
            print("rushikesh")
            sleep(1)
class name2(Thread):
    def run(self):
        for i in range(5):
            print("swami")
            sleep(1)
obj1=name1()
obj2=name2()
obj1.start()
sleep(0.5)
obj2.start()
obj1.join()
obj2.join()
print("good bye")
from threading import *
from time import sleep
class calculator(Thread):
    def run(self):
        for i in range(1,11):
            print('2*',i,'=',2*i)
            sleep(1)
class display(Thread):
    def run(self):
        for i in range(1,11):
            print(i)
            sleep(1)
obj1=calculator()
obj2=display()
obj1.start()
sleep(0.2)
obj2.start()'''
from threading import Thread
from time import sleep

class info1(Thread):
    def run(self):
        for i in range(10):
            print('shahid manzoor')
            sleep(1)

class info2(Thread):
    def run(self):
        for i in range(10):
            print("Talib Manzoor")
            sleep(1)

obj1=info1()
obj1.start()
sleep(0.1)
obj2=info2()
obj2.start()
obj1.join()
print("process completed")

    
