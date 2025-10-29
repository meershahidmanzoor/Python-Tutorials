from math import *
print(5**3)   #power
print(5//2)   #floor division
print(bin(5),bin(6),bin(4))
print(5 & 6)  #binary addition(&&)
print(5|6)    #binary addition (||)
print(bin(7))
print(5^6)    #binary addition (only one of bits=1)

#(<<) is called right shift it usually increases one bit at last(doubles)
print(bin(9))
print(9<<1)
print(bin(18))

#(>>) is called left shift it usually decreases one bit at last(halves)
print(bin(9))
print(9>>1)
print(bin(4))

#dec to bin,oct and hexa decimal
print(bin(9))
print(oct(9))
print(hex(9))
 
#bin,oct and hexa decimal to dec
print(0b100)
print(0b1001)
print(0o11)

print(~7)  #multiplies number by (-1) then subtracts -1 from it
print(~-8)

print(pow(5,2))
print(sqrt(25))
print(ceil(9.8))
print(ceil(9.4))
print(floor(9.7))
print(floor(9.3))

#to evaluate any expression--->>>>(eval)
x=input("enter any expression:->")
print(eval(x))