marks=float(input("enter your marks : "))
if(100<marks or marks<0):
    print("Enter valid marks ")
elif(90<=marks<=100):
    print("You got Grade - [A]")
elif(75<=marks<=89):
    print("You got Grade - [B]")
elif(60<=marks<=74):
    print("You got Grade - [C]")
elif(40<=marks<=59):
    print("You got Grade - [D]")
else:
    print("You got failed in this subject")
