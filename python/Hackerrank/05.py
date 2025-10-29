Distance=int(input("Enter the distance:"))
Energy=int(input("Enter the Energy:"))
cDistance=0
Juicestalls=0
while Distance>0:
    if Energy<0:
        Juicestalls+=1
        Energy+=1
    else :
        Distance-=1
        Energy-=1
        cDistance+=1
    
print("Distance Remaining:",Distance)
print("Energy remaining:",Energy)
print("visited juiceStalls",Juicestalls)
'''
no of stalls
distane of ith stall from home
available stalls
litres of juice
distance from home to school
initial energy=5
'''
