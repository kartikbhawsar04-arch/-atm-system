import json
import os



DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "atm_data.json")
MAX_PIN_ATTEMPTS = 3


def load_data():
    """Read and return account data from the JSON file."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: atm_data.json file not found.")
        return None
    except json.JSONDecodeError:
        print("Error: atm_data.json contains invalid JSON data.")
        return None


def save_data(data):
    """Save updated account data back to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def authenticate_pin():
    """Verify the user's PIN with a maximum of 3 attempts."""
    data = load_data()
    if data is None:
        return False

    correct_pin = data.get("pin")
    attempts = 0

    while attempts < MAX_PIN_ATTEMPTS:
        try:
            entered_pin = int(input("Enter your ATM PIN: "))
        except ValueError:
            attempts += 1
            remaining = MAX_PIN_ATTEMPTS - attempts
            print(f"Invalid input. Please enter a numeric PIN. Attempts left: {remaining}")
            continue

        if entered_pin == correct_pin:
            print(f"\nAuthentication successful! Welcome, {data['name']}.")
            return True
        else:
            attempts += 1
            remaining = MAX_PIN_ATTEMPTS - attempts
            if remaining > 0:
                print(f"Incorrect PIN. Please try again. Attempts left: {remaining}")
            else:
                print("Too many incorrect PIN attempts. Access denied.")

    return False


def check_balance():
    """Display the account holder's name and latest balance from JSON."""
    data = load_data()
    if data is None:
        return

    print("\n--- Account Balance ---")
    print(f"Account Holder : {data['name']}")
    print(f"Current Balance: ₹{data['balance']:,.2f}")


def deposit_money():
    """Deposit a valid positive amount and update JSON."""
    data = load_data()
    if data is None:
        return

    try:
        amount = float(input("Enter amount to deposit: ₹"))
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    if amount <= 0:
        print("Deposit amount must be greater than zero.")
        return

    data["balance"] += amount
    data["transactions"].append({
        "type": "Deposit",
        "amount": amount
    })
    save_data(data)
    print(f"₹{amount:,.2f} deposited successfully.")
    print(f"Updated Balance: ₹{data['balance']:,.2f}")


def withdraw_money():
    """Withdraw a valid positive amount if sufficient balance exists."""
    data = load_data()
    if data is None:
        return

    try:
        amount = float(input("Enter amount to withdraw: ₹"))
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    if amount <= 0:
        print("Withdrawal amount must be greater than zero.")
        return

    if amount > data["balance"]:
        print(f"Insufficient balance. Available balance: ₹{data['balance']:,.2f}")
        return

    data["balance"] -= amount
    data["transactions"].append({
        "type": "Withdrawal",
        "amount": amount
    })
    save_data(data)
    print(f"₹{amount:,.2f} withdrawn successfully.")
    print(f"Updated Balance: ₹{data['balance']:,.2f}")


def mini_statement():
    """Display previous transactions from the JSON file."""
    data = load_data()
    if data is None:
        return

    transactions = data.get("transactions", [])
    print("\n--- Mini Statement ---")
    if not transactions:
        print("No transactions found.")
    else:
        for index, txn in enumerate(transactions, start=1):
            print(f"{index}. {txn['type']:<10} : ₹{txn['amount']:,.2f}")
    print(f"Current Balance: ₹{data['balance']:,.2f}")


def atm_menu():
    """Display the main ATM menu until the user selects Exit."""
    while True:
        print("\nWELCOME TO PYTHON ATM")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            check_balance()
        elif choice == "2":
            deposit_money()
        elif choice == "3":
            withdraw_money()
        elif choice == "4":
            mini_statement()
        elif choice == "5":
            print("Thank you for using Python ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please select a valid option (1-5).")


def main():
    if authenticate_pin():
        atm_menu()


if __name__ == "__main__":
    main()
