# ATM Banking System

A robust and secure Python-based command-line interface (CLI) application that simulates real-world ATM banking operations. This project focuses on implementing security best practices, input handling, and multi-threading.

## 🚀 Key Features

- **Multi-threaded Security Monitor:** Utilizes the `threading` library to track session inactivity and automatically terminate the session after 120 seconds.
- **Secure Authentication:** Implements a user-login mechanism with a strict 3-attempt limit for maximum security.
- **Financial Transaction Logic:**
  - **Deposit:** Validates numeric input and enforces a business rule (must be a multiple of $5, max $500).
  - **Withdrawal:** Checks against the available account balance and enforces transaction limits ($500 max).
- **Robust Error Handling:** Uses `try-except` blocks to handle non-numeric inputs gracefully, preventing application crashes.

## 🛠 Technologies & Concepts
* **Language:** Python
* **Concepts:** Multi-threading, Input Validation, Session Management, Clean Code Principles.

## 📂 Project Structure
- `atm_simulator.py`: Contains the main logic, functions, and the threading monitor.

## 💡 How to Run
Prerequisites: Ensure you have Python installed on your system.

Download: Clone this repository or download the source code.

Run: Execute the following command in your terminal:

Bash
python atm_simulator.py
Login: Once the program starts, you will be prompted to enter your credentials.

Username: yaqeen ababneh

Password: yaqeen1234()@#
Note: You have only 3 attempts to log in successfully before the system terminates

    Libraries: * threading: For the background session timeout timer.
time: For managing system delays and session duration.
os: For controlled session termination.
