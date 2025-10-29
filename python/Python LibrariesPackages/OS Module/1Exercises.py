import os
#list of files :->
myfiles = os.listdir("python\Python LibrariesPackages\OS Module")
print(myfiles)
#changing directory to work into this only:->>>
os.chdir("python\Python LibrariesPackages\OS Module")
#Method:->
j=1
for i in myfiles: 
    os.rename(i,f"{j}{i.capitalize()}")
    j=j+1
