# # # # # # # # # # # # # # # # # # # # class Demo:
# # # # # # # # # # # # # # # # # # # #     def check(self):
# # # # # # # # # # # # # # # # # # # #         return "Demo's check"
# # # # # # # # # # # # # # # # # # # #     def display(self):
# # # # # # # # # # # # # # # # # # # #         print(self.check())
# # # # # # # # # # # # # # # # # # # # class Demo_Derived(Demo):
# # # # # # # # # # # # # # # # # # # #     def check(self):
# # # # # # # # # # # # # # # # # # # #         return "Derived's check"
# # # # # # # # # # # # # # # # # # # # Demo().display()
# # # # # # # # # # # # # # # # # # # # Demo_Derived().display()
# # # # # # # # # # # # # # # # # # # import math
# # # # # # # # # # # # # # # # # # # print(math.fsum([.1 for i in range(20)]))
# # # # # # # # # # # # # # # # # # class test:
# # # # # # # # # # # # # # # # # #     def __init__(self) -> None:
# # # # # # # # # # # # # # # # # #         self.variable='Old'
# # # # # # # # # # # # # # # # # #         self.Change((self.variable))
# # # # # # # # # # # # # # # # # #     def Change(self,var):
# # # # # # # # # # # # # # # # # #         var='New'
# # # # # # # # # # # # # # # # # # obj=test()
# # # # # # # # # # # # # # # # # # print(obj.variable)
# # # # # # # # # # # # # # # # # def find(a,**b):
# # # # # # # # # # # # # # # # #     print(type(b))
# # # # # # # # # # # # # # # # # find('letters',A='1',B='2')
# # # # # # # # # # # # # # # # import time


# # # # # # # # # # # # # # # # s=time.time()
# # # # # # # # # # # # # # # # t=time.time()
# # # # # # # # # # # # # # # # print(s==t)
# # # # # # # # # # # # # # # print('cba'.maketrans('abc','123'))
# # # # # # # # # # # # # # import datetime
# # # # # # # # # # # # # # d1=datetime.datetime.today()
# # # # # # # # # # # # # # d2=datetime.datetime.today()
# # # # # # # # # # # # # # print(d1==d2)
# # # # # # # # # # # # # import re
# # # # # # # # # # # # # sen='we are humans'
# # # # # # # # # # # # # matched=re.match(r'(.*)(.*?)(.*)',sen)
# # # # # # # # # # # # # print(matched.group(2))
# # # # # # # # # # # # t=32.00
# # # # # # # # # # # # x=[round((x-32)*5/9)for x in t]
# # # # # # # # # # # [j for i in range(2,8) for j in range(i*2,50,i)]
# # # # # # # # # # i=0
# # # # # # # # # # while i<5:
# # # # # # # # # #     print(i)
# # # # # # # # # #     i+=1
# # # # # # # # # #     if i==3:
# # # # # # # # # #         break
# # # # # # # # # #     else:
# # # # # # # # # #         print(0)
# # # # # # # # # if(9<0) and (0<-9):
# # # # # # # # #     print("Hello")
# # # # # # # # # elif(9>0) or False:
# # # # # # # # #     print("good")
# # # # # # # # # else:
# # # # # # # # #     print("bad")
# # # # # # # # print('abcd'.translate('a'.maketrans('abc','bcd')))
# # # # # # # import turtle
# # # # # # # t=turtle.Pen()
# # # # # # # t.right(90)
# # # # # # # t.forward(100)
# # # # # # # t.heading()
# # # # # # print(t[5])
# # # # # from datetime import datetime


# # # # # tday=datetime.today()
# # # # # bday=datetime.date(2017,9,18)
# # # # # tday=bday-tday
# # # # # print(tday.resolution)
# # # # # print(tday.seconds)
# # # # # print(tday.max)
# # # # # print(tday.months)
# # # # >>>"abcd"[2:]
# # # print('%s'%((1.23,),))
# # a={1,2,3}
# # b={3,4,5}
# # print(len(a+b))
# list1=[2,33,222,14,25]
# print(list1[:-1])