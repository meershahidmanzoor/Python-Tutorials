#factorial using recursion
def factorial(n):
    if (n==0 or n==1):
        return 1
    else:
        return (n*factorial(n-1))

        
a=int(input("enter any number->"))
result=factorial(a)
print(result)