import numpy as np
str1="Shahid"
str2="Manzoor"
res=np.char.add(str1,str2)
print(res)
name=np.char.capitalize("1234")
print(name)
name=np.char.lower(name)
print(name)
name=np.char.upper(name)
print(name)
print(np.char.isalpha(name))
print(np.char.isdecimal(name))
print(np.char.isdigit(name))
print(np.char.isdecimal(name))
print(np.char.isnumeric(name))
print(np.char.islower("shahid"))
print(np.char.isupper("SHAHID"))
print(np.char.count("Shahid",'h'))
print(np.char.endswith("Shahid",'d'))
mystr="i love C++"
mystr=np.char.replace(mystr,"C++",'python')
print(mystr)
print(np.char.encode(mystr))
