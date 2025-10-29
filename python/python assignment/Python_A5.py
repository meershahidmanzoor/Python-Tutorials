#To check whether the entered string is a Palindrome or Not
string=input("enter any string:--->>")
string1=string[::-1]
if string==string1:
    print(string,"is a palindrome")
else:
     print(string,"is not a palindrome")
#concatination
string1=input("enter the first string--->")
string2=input("enter the 2nd string----->")
string3=string1+" "+string2
print(string3)

#slicing on a given string
name=input("enter ther string----->>")
print(name[:1])
print(name[::-1])
print(name[:1],end="")
print(name[-1:])

#indexing

string=input("enter any string--->")
char=input("enter the character of which you want index:--> ")
print(string.index(char))



#repition/multiply
code=input("enter the string:---->>")
a=int(input("how many times you want to repeat the string--->"))
print(code*a)
print(code[3:-1:]*a)

#count of each word in sentence
sentence=input("enter any sentence---->>>")
a=input("enter the character of which you want to get the count")
print(sentence.count(a))

#uppercase and lowercase
string=input("enter any string------>>>")
if string.islower()==True:
    print(string)
    string1=string.upper()
    print(string1)
else:
    string1=string.lower()
    print(string)
    print(string1)

