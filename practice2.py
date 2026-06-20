marks=int(input("enter your marks"))

if marks>=75:
   print("grade A")
else:
   if marks>=60:
    print("grade B")
   else:
    if marks>=50:
     print("grade C")
    else:
     if marks>=35:
      print("grade D")
     else:
      if marks<=35:
       print("FAIL")
      else:
       print("invalid marks")
    