# Problem: Ticket Fare Calculator
# Calculate final ticket price with 50% discount for age < 12 and 40% discount for age >= 60.
age=int(input("Enter your age "))
ticket_bp=float(input("enter base price of ticket "))
#ticket_bp = ticket base price
if(age<12):
  print(f"payable amount :{(ticket_bp-(ticket_bp*50)/100):.2f}")
elif(age>=60):
  print(f"payable amount : {(ticket_bp-(ticket_bp*40)/100):.2f}")
else:
  print(f"payable amount : {ticket_bp}")
