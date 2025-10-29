'''f=open("python\python lec\File handling\Myfile.txt",'r')
f1=open("python\python lec\File handling\Myfile_01.txt",'a')
for i in f:
    f1.write(i)
f=open("python\python lec\File handling\Mypic.png",'rb')
f1=open("python\python lec\File handling\Mypic_01.png",'wb')
for i in f:
    f1.write(i)
    
f=open("python\python lectures\File handling\PHOTO.jpeg",'rb')
f1=open("python\python lectures\File handling\myphoto.png",'wb')
for i in f:
    f1.write(i)
#to check whether the file is available/present:->>>>
import os
#f=open('python\python lectures\File handling\data.txt','w')
print(os.path.isfile('python\python lectures\File handling\data.txt'))
f=open('python\python lectures\File handling\data.txt','w')

#checks whether file is readable/writable:->>>>
print(f.readable()) 
print(f.writable())

#checking cursor position in file ----->>>>>>>>
f=open("python\python lectures\File handling\data.txt",'r')
print(f.tell())
f.read(3)
print(f.tell())  
f.read()
print(f.tell())
f.close()

#change file pointer in file----->>>>>>>>>>>>
f=open("python\python lectures\File handling\data.txt",'rb')
print(f.seek(0))
print(f.read(3))
x=f.seek(0) #-----changes cursor to 0 position again
print(x)
print(f.read())'''


'''#To copy data of one file to another filr------>>>>>
f=open("python\python lectures\File handling\data.txt",'r')
f1=open("python\python lectures\File handling\emoji.txt",'a+')
for i in f:
    f1.write(i)
f1.write('manzoor')'''

f=open("python\python lectures\File handling\myphoto_01.jpeg",'rb')
x=f.read()
print(x)