totalbill=int(input("enter total bill "))
tip=float(input("enter tip percentage "))
frndscount=int(input("enter no of frnds "))
total=(totalbill+(totalbill*tip)/100)/frndscount
print(f"{total:.2f}")
