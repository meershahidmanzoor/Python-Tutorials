#0-------------------------15
#-----5------7-----10--------
#-----(0+5)--------0+10------15
#-----5------3------5--------
#  e=5,,,d=15
# at 5,e=5,->5+2=7
#at 7,e=5,->5+1=6
#at 10,e=3,->3+5=8
'''
N=int(input("Enter the number of juice stalls:->"))
print("Enter the distance of each stall:")
JuiceStall_dist=[]
for i in range(N):
    x=int(input())
    JuiceStall_dist.append(x)
JuiceStall_dist.sort()
J_available=int(input("Enter the number of juice stalls availble:->"))
J_available=N   #always equal
Litres_at_Stalls=[]
print("Enter the no. of litres at each stall:")
for i in range(N):
    y=int(input())
    Litres_at_Stalls.append(y)
D=int(input("Enter the total distance:->"))
E=int(input("Enter the Initial Energy:->"))
Max=0
for i in Litres_at_Stalls:
    if i+E>=D:
        Max=i
if E>=D:
    print(0)
else:
    X=0
    c=0
    while X!=D and E>0:
        E-=1
        X+=1
        if (D-X)>E:
            for i in range(len(JuiceStall_dist)):
                if JuiceStall_dist[i]==X:
                    E+=Litres_at_Stalls[i]
                    c+=1
                    break
                else:
                    pass
if E<0:
    print(-1)
else:
    print(c)
        
'''
def visited(dist,lit,distance,initEnergy):

distance_covered = 0

i = 0

while i < len(dist) and initEnergy>= dist[i]-distance_covered and distance_covered <= distance :

if i == 0:

a = dist[i]

else:

a = dist[i]-dist[i-1]

distance_covered = distance_covered + initEnergy

initEnergy = initEnergy - a + lit[i]

i+=1

dist_left = distance_covered + initEnergy

if dist_left >= distance:

return i

else:

return -1