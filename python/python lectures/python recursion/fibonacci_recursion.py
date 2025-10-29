def fib(i):
    if i<=1:
        return 0
    elif i==1:
        return 0
    else:
        return((fib(i-1))+ (fib(i-2)))

x=int(input("enter the no.of terms"))
for i in range(x):
    s=fib(i)
    print(s,end=" ")
