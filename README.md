# Smart ATM System
A simple Python mini project that simulates basic ATM/bank operations using OOP.
It supports deposit, withdrawal, balance check, and money transfer between accounts.
A minimum balance of ₹100 must always be maintained.

---


## Project Structure

```
Smart_Atm/
├── bank_account.py   # BankAccount class (OOP logic)
├── main.py           # Runs and tests all tasks
├── README.md         # Project documentation
└── .gitignore        # Files/folders ignored by git
```

- **`bank_account.py`** → contains the `BankAccount` class with `deposit()`, `withdraw()`, `check_balance()`, `transfer_money()`
- **`main.py`** → imports `BankAccount` and performs the tasks
- **`README.md`** → this file
- **`.gitignore`** → ignores cache/temp files (e.g. `__pycache__/`)

---

## Tasks Covered (in `main.py`)

1. Minimum balance rule (₹100)
2. Create two accounts and check balances separately
3. Transfer money between two accounts
4. Balance kept private using `_balance`

---

## Requirements

- Python 3.x installed on your system

Check your Python version:
```bash
python3 --version
```

---

##  How to Clone and Run

1. **Clone the repository**
```bash
git clone <your-repo-url>
```

2. **Navigate into the project folder**
```bash
cd Smart_Atm
```

3. **Run the script**
```bash
python main.py
```



##  OOP Topics Covered

- Class & Object
- Constructor (`__init__`)
- Instance Variables
- Class Variable (`MIN_BALANCE`)
- Encapsulation (`_balance`)
- Methods
