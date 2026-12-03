""" Problem: Bill Splitter
Take total bill, tip percentage, and number of friends as input, 
and print each person's share up to 2 decimal places."""
totalbill=int(input("enter total bill "))
tip=float(input("enter tip percentage "))
frndscount=int(input("enter no of frnds "))
total=(totalbill+(totalbill*tip)/100)/frndscount
print(f"{total:.2f}")
