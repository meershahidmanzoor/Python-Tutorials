seats=[]
n=int(input("Enter total no.of seats:->"))
for i in range(1,n+1):
    seats.append(i)
print("Seat numbers are:->")
for i in seats:
    print(i,end=" | ")
while True:
    seat=int(input("\nenter your seat number:->>"))
    if seat%12==0 or seat%12==1 or seat%12==6 or seat%12==7: 
     print("The entered seat is Window seat") 
    if seat%12==2 or seat%12==5 or seat%12==8 or seat%12==11: 
     print("The entered seat is Middle seat") 
    if seat%12==3 or seat%12==4 or seat%12==9 or seat%12==10: 
     print("The entered seat is Aisle seat") 
    if seat%12==0:
        print("Opposite seat=",seat-11)
    if seat%12==1:
        print("Opposite seat=",seat+11)
    if seat%12==6:
        print("Opposite seat=",seat+1)
    if seat%12==7:
        print("Opposite seat=",seat-1)
    if seat%12==2:
        print("Opposite seat=",seat+9)
    if seat%12==5:
        print("Opposite seat=",seat+3)
    if seat%12==8:
        print("Opposite seat=",seat-3)
    if seat%12==11:
        print("Opposite seat=",seat-9)
    if seat%12==3:
        print("Opposite seat=",seat+7)
    if seat%12==4:
        print("Opposite seat=",seat+5)
    if seat%12==9:
        print("Opposite seat=",seat-5)
    if seat%12==10:
        print("Opposite seat=",seat-7)

        
        



        


        
      

    
        



