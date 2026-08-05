# Banking Program

A simple Python console application that simulates basic banking operations using a text-based menu. This project demonstrates how to manage account balance, deposit funds, withdraw funds, and handle user input safely.

## 🚀 Features

- Show current account balance
- Deposit money into the account
- Withdraw money from the account
- Validate numeric input and prevent invalid operations
- Simple menu-driven user interaction
- Graceful exit with a thank-you message

## 🧠 How It Works

The application maintains a single account balance stored in memory while the program runs. The user selects one of four options from the menu:

1. Show Balance
2. Deposit
3. Withdraw
4. Exit

Input is validated so that:
- deposit amounts must be positive
- withdrawal amounts must be positive and less than or equal to the available balance
- invalid menu choices are handled with a friendly error message

## 📁 Project Structure

- `main.py` — Main application file containing the program logic
- `README.md` — Project documentation

## 🧪 Requirements

- Python 3.10 or newer

The code uses the `match` statement introduced in Python 3.10.

## 💻 How to Run

1. Open a terminal or command prompt.
2. Navigate to the project directory:
   ```bash
   cd "d:/learning/python learning/excersise/banking_program"
   ```
3. Run the program:
   ```bash
   python main.py
   ```

## 📌 Usage

After starting the program, enter one of the menu choices:

- `1` to display the current balance
- `2` to deposit money into the account
- `3` to withdraw money from the account
- `4` to exit the program

Example flow:

- Choose `2` and enter `100` to deposit ₹100.00
- Choose `1` to show the balance
- Choose `3` and enter `50` to withdraw ₹50.00
- Choose `4` to close the application

## 🔧 Code Overview

### `show_balance(balance)`
Displays the current account balance with two decimal places.

### `deposit()`
Prompts the user for a deposit amount and returns a valid positive amount. If the input is invalid, it returns `0`.

### `withdraw(balance)`
Prompts the user for a withdrawal amount and returns the amount if it is valid and available. Otherwise, it returns `0`.

### `main()`
- Initializes the balance to `0.0`
- Repeats the menu loop until the user chooses to exit
- Updates account balance based on deposit and withdrawal operations

## ✅ Possible Improvements

- Add support for multiple accounts
- Save account state to a file or database
- Add transaction history
- Improve user experience with clearer prompts and error messages
- Add tests for deposit and withdrawal functions

## 📄 License

This project is open source and available for personal learning and experimentation.
