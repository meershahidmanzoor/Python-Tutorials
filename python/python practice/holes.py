def check(text):
   holes=0
   single=["A","D","O","P","Q","R","a","b","d","g","o","p","q","0","6","9"]
   double=["B","8"]
   for i in text:
       if i in single:
           holes=holes+1
       elif i in double:
           holes =holes+2
       else:
           pass
   print(holes)
while True:
    text=input("Enter you string:")
    check(text)




