'''import re
#re:->regular expressions
#search,match,findall,split
string="welcome to the python world"
p= re.search("welcome",string)   #to search string in a given string
if p:   
    print("yes")
else:
    True
s=re.match("welcome to the python world",string)  #to match the string with another string
if s:
    print("yes")
t=re.findall("welcome",string)      #to find the words present in the given string
print(t)'''
import re


'''re functions:->search,findall,match,split,sub'''  
#match is used to compare every letter of string---->>>>
txt = "Spain is a country"
txt1="Spain is a country"
if re.match(txt,txt1):
    print("yes!")
else:
    print("no!")

#search is used to search whether the given string is present in sentence or not
txt2="Spain"
if re.search(txt2,txt):
    print("yes")

#findall is used to search whether the word is present in string
sent="i ,love, python,c,cpp"
x="python"
if re.findall(x,sent):
    print("yes@@@")

#split function coverts the string into list
mylist=sent.split(",")
print(mylist)

#sub function is used to change or replace any part of string
mystring="Tahir"
print(mystring)
new_string=re.sub(r"Tahir","Gashu",mystring)
print(new_string)

new_txt=re.sub("\s"," 5 ",txt)
print(new_txt)