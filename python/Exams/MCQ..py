# # /# # # # # #include<stdio.h>
# # # # # # # #include<string.h>
# # # # # # # #include<stdlib.h>
# # # # # # # int main(){
# # # # # # #     char s[]="cppbuz";
# # # # # # #     int l,si;
# # # # # # #     l=strlen(s);
# # # # # # #     si=sizeof(s);
# # # # # # #     printf("%d\n%d",l,si);
# # # # # # #     return 0;
# # # # # # # }
# # # # # # a=int(input())
# # # # # # b=int(input())
# # # # # # if a<=0:
# # # # # #     b+=1
# # # # # # else:
# # # # # #     a+=1
# # # # # # print(a,b)

# # # # # a=[1,2,3,4,5]
# # # # # s=0
# # # # # for ele in a:
# # # # #     s+=ele
# # # # # print(s)

# # # # c=0
# # # # while True:
# # # #     if c%3==0:
# # # #         print(c,end=" ")
# # # #     if (c>15):
# # # #         break
# # # #     c+=1

# # # def solve(a,b):
# # #     return b if a==0 else solve(b%a,a)
# # # print(solve(20,50))
# # a=["s","M","t","w"]
# # print(a[-3:-1])
# w="python programming "
# n=len(w)
# w1=w.upper()
# w2=w.lower()
# cw=""
# for i in range(n):
#     if i%2==0:
#         cw+=w2[i]
#     else:
#         cw+=w1[i]
# print(cw)

a="4,5"
nums=a.split(",")
x,y=nums
p=int(x)*int(y)
print(p)