#product of no's of list except using
list = [1, 2, 3, 4, 5, 0]
a = list[0]
b = list[1]
c = list[2]
d = list[3]
e = list[4]
#f = list[5]
product = (a*b*c*d*e)
print(product)


 


#print hello 
print("Hello")

 


#getting input from user
a=int(input("enter the value of a"))
print(a)

 

#adding two numbers
a=int(input("enter ist no"))
b=int(input("enter 2nd no"))
c=a+b
print(c)


 

#subtract two numbers
a=int(input("enter ist no"))
b=int(input("enter 2nd no"))
c=a-b
print(c)



 



#check even or odd
a=int(input("enter any number"))
if a%2==0:
    print("even")
else:
    print("odd")    




 




#check vowel or consonant
ch=(input("enter any character"))
if ch=='a' or ch=='e' or ch=='i' or ch=='o' or ch=='u' or ch=='A' or ch=='E' or ch=='I' or ch=='O' or ch=='u':
    print(ch,"is a vowel")
else:
    print(ch,"consonant")    



 
	











#check alphabet or not in string
string='shahid'
print(string.isalpha())
string2='shahid2003'
print(string2.isalpha())




 




#add,subtract,multiply and division
a=int(input("enter ist no"))
b=int(input("enter 2nd no"))
add=a+b
sub=a-b
mul=a*b
div=a/b
print("addition equal to",add)
print("subtraction equal to",sub)
print("multiplication equal to",sub)
print("division equal to",div)



 

#check whether the entered no is prime or not
a = int(input("enter any number"))
if a<=1:
    print("not prime")
else:
    for i in range(2,a):
        if(a % i )== 0:
            print("not prime")
            break
    else:
            print("prime")






      
 
