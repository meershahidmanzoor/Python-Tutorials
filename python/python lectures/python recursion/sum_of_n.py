import sys
r=sys.getrecursionlimit()  #checking the recursion limit by default
print(r)
sys.setrecursionlimit(2000)  #setting recursion limit manually
def sum(n):
    if n==1:
        return 1
    else:
         return(n+sum(n-1))

a=int(input("enter the limit upto which you want the sum"))
print(sum(a))

