a=10
b=20
c=30
print(a != b)
print(b != c)
a=10
b=20
print(a<b or b==a)
print(not a>b)
print(not a<b)
a=25
print(bin(25))
print(0b11001)
print(oct(25))
print(hex(25))
print(hex(10))
print(0xf)
print(0b110011010)
print(0o31)
a=10
b=20
a=a+b
b=a-b
a=a-b
print(a,b)
a,b=b,a
print(a,b==b,a)
a=12
print(~a)
print(bin(-13))
print(12 & 13)
print(12 | 13)
print(25 & 26)
print(12 ^ 13)
print(10<<2)
print(10>>2)

import math as m
print(m.sqrt(25))
print(m.ceil(2.9))
print(m.pow(5,3))
print(m.pi)
print(m.e)
a=[1,2,3,4]
c=sum(a)
print(c)
result=eval(input("enter any character"))
print(result)