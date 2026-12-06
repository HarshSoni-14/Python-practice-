"""
Problem: ATM PIN Guard
Set a secret 4-digit PIN in the program. Using a while loop, give the user a maximum of 3 attempts to enter the correct PIN.
- If the entered PIN matches, print "Access Granted! Welcome." and stop the loop.
- If incorrect, display how many attempts remain.
- If all 3 attempts fail, print "Card Blocked!".
"""

pin = "6567"
i = 2
while (i >= 0):
    password = input("enter password: ")
    if (password == pin):
        print("access granted! Welcome ")
        break
    else:
        print(f" password incorrect : {i} attempts left")
        if (i == 0):
            print("Sorry your card is blocked")
        i -= 1
      
