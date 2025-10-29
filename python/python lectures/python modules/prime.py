def prime(num):
    for i in range(2,num):
        if num%i==0:
            flag=0
            break
    else:
            flag=1
            
    if flag==0:
        print("not prime")
    else:
        print("prime")
