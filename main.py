from smart_atm import BankAccount

def main():
    # ---------- Task 1: Minimum balance rule ----------
    print("Task 1:Minimum Balance Rule accounts below ₹100 will raise an error")
    # low_balance_account = BankAccount("Rahul", 50)  
    # low_balance_account.check_balance()  

 # ---------- Task 2: Create two accounts and test separately ----------
    print("\n Task 2: Two Accounts  and check balance")
    a = BankAccount("Rahul", 800)
    b = BankAccount("Chandu", 400)
    a.check_balance()
    b.check_balance()
    a.deposit(200)
    b.withdraw(150)
    a.check_balance()
    b.check_balance()

    # ---------- Task 3: Transfer money between accounts ----------
    print("\n Task 3: Transfer Money ")
    a.transfer_money(b,300)
    a.check_balance()
    b.check_balance()

if __name__ =="__main__"  :
    main()


