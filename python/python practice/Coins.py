while True:
    c1=int(input("Enter ist coin:->"))
    c2=int(input("Enter 2nd coin:->"))
    amount=int(input("Enter the amount you want to get:->"))
    flag=0
    temp=amount
    while temp >=c2:
        temp=temp-c1
        if temp%c2==0:
            flag=1
            break
        else:
            flag=0
    if flag==1:
        print("YES")
    else:
        print("NO")
