# Password Strength Checker

A simple Python tool that evaluates the strength of a password and provides actionable suggestions to improve its security.

## Features
- Checks password length (minimum 8 characters, 12+ recommended).
- Verifies the presence of uppercase letters (A-Z).
- Verifies the presence of lowercase letters (a-z).
- Checks for digits (0-9).
- Checks for special characters (e.g., !@#$%^&*).
- Classifies the password as *Weak*, *Medium*, or *Very Strong* with tailored improvement tips.

## How to Run
No external libraries are required (uses Python's built-in re module). Run the script from your terminal:

```bash
python password_checker.py
```

## For Example
Enter password to check: mohammad_azzam

-- Result —
Strength: Weak

Suggestions:
- Add at least one uppercase letter (A-Z).
- Add at least one digit (0-9).
- Add at least one special character.
