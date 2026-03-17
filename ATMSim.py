# Simple ATM Simulator

# Fixed PIN and balance
PIN = 1234
balance = 5000


entered_pin = int(input("Enter your PIN: "))

if entered_pin == PIN:
    
    amount = int(input("Enter amount to withdraw: "))
    
    if amount <= 0:
        print("Invalid amount. Please enter a positive value.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance -= amount
        print("Withdrawal successful!")
        print("Updated balance:", balance)
else:
    print("Incorrect PIN. Access denied.")