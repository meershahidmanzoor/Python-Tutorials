val=int(input())
val1=int(input())
dollar=0
dollar1=0
if val==2 :
    dollar+=2
elif val==3 :
    dollar+=3
elif val==4 :
    dollar+=4
else:
    if val%2==0:
        dollar+=int(val/2)
    if val%3==0:
        dollar+=int(val/3)
    if val%4==0:
        dollar+=int(val/4)

if val1==2 :
    dollar1+=2
elif val1==3:
    dollar1+=3
elif val1==4:
    dollar1+=4
else:
    if val1%2==0:
        dollar1+=int(val1/2)
    if val1%3==0:
        dollar1+=int(val1/3)
    if val1%4==0:
        dollar1+=int(val1/4)
print(dollar)
print(dollar1)