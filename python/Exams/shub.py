'''import statistics as st
str=input()
str=list(str)
print(st.mode(str))'''
str=input()
count=0
max_freq=0
for i in range(len(str)):
    if str.count(str[i])>count:
        max_freq=str[i]
        count=str.count(str[i])
                               
print(max_freq)