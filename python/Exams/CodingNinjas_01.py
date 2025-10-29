def candydivison():
        N=int(input())
        List= list(map(int, input().split(' ')[:N])) 
        s=sum(List)
        if s%2==0:
            return 1
        else:
            return 0
T=int(input())
while T>0:
    T=T-1
    candydivison() 