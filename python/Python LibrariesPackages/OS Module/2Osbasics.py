import os

#Get Current Working Directory:->
print(os.getcwd())

#read file from current directory:->>>
f=open("python\python lectures\File handling\data.txt")
print(f.read())

#Change  Current Working Directory to C://:->
#os.chdir("C://")

#get all the folders present in any Directory
print(os.listdir("C://"))

#Create any folder in Current Directory
#os.mkdir("This")

#Create folder inside folder in Current Directory
#os.makedirs("This/That/My")

#Rename any Folder:
#os.rename("python\Python LibrariesPackages\OS Module\Shahid.txt","yourShahid.txt")

#Read Environment:->
print(os.environ.get('PATH'))

#Join Two Directories or Paths:to get Directory in optimal order:->
print(os.path.join("C://"),"python\Python LibrariesPackages\OS Module\Harry.txt")

#To check whether any folder or directory is present:->
print(os.path.exists("C://Program Files"))
print(os.path.isdir("C://Program Files"))
print(os.path.isfile("C://Program Files"))
#true ->exists
#False->not exists

