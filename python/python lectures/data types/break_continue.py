i=1
for i in range(1,10):
  if i==7:
    continue
  print(i)
i=[1,2,4,6,8,9]
for num in i:
  if num%5==0:
   print(num)
   break  
else:
  print("not found")
num=int(input("enter no"))
i=2
while i<num:
  if num%i==0:
    print(" not prime")
    break
  else:
    print("prime")
    break
i=i+1
num=int(input("enter no"))
for i in range(2,num):
  if num%i==0:
    print("not prime")
    break
else:
    print("prime")