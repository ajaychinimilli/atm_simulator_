balance = 10000
pin = "1234"
attempts = 3

while attempts > 0:
    entered_pin = input("Enter your 4-digit PIN: ")
    if entered_pin == pin:
        print("\nLogin Successful!\n")
        break
    else:
        attempts -= 1
        print(f"Wrong PIN! {attempts} attempt(s) left.\n")

if attempts == 0:
    print("Too many wrong attempts. Card blocked.")
    exit()

while True:
    print("===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        print(f"Your current balance is ₹{balance}\n")

    elif choice == "2":
        amount = int(input("Enter amount to deposit: ₹"))
        if amount > 0:
            balance += amount
            print(f"₹{amount} deposited successfully.\n")
        else:
            print("Invalid amount!\n")

    elif choice == "3":
        amount = int(input("Enter amount to withdraw: ₹"))
        if 0 < amount <= balance:
            balance -= amount
            print(f"₹{amount} withdrawn successfully.\n")
        else:
            print("Insufficient balance or invalid amount!\n")

    elif choice == "4":
        print("Thank you for using the ATM. Goodbye!")
        break

    else:
        print("Invalid option. Please select between 1-4.\n")
