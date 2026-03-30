#  Task 5: Password Strength Checker

##  Overview

This project is a Python-based Password Strength Checker that evaluates the strength of a user-entered password using predefined security rules. It ensures that the password meets essential criteria like length, uppercase letters, numbers, and special characters.

---

##  Objective

* Learn string manipulation in Python
* Understand and use the `re` (Regular Expressions) module
* Implement input validation and condition checking


##  Project Structure

```bash
task5/
│── password_checker.py
│── README.md
```

---

##  How to Run

1. Clone the repository:

```bash
git clone <your-repo-link>
```

2. Navigate to the project folder:

```bash
cd task5
```

3. Run the script:

```bash
python password_checker.py
```

---

##  Features

* Checks minimum password length (≥ 8 characters)
* Ensures at least one uppercase letter
* Ensures at least one number
* Ensures at least one special character
* Provides feedback: **Strong** or **Weak**

---

##  Concepts Covered

* String Handling
* Regular Expressions (`re.search`)
* Conditional Statements
* Input Validation

---

## Example

### Input:

```
Enter your password: Karthik@123
```

### Output:

```
Strong Password ✅
```

---

##  Weak Password Examples

* `abc123` → No uppercase & special character
* `Password` → No number & special character
* `pass@1` → Too short

---

##  Important Notes

* This is a basic checker and not suitable for production-level security
* For real-world applications, use hashing and encryption techniques

---

##  Future Improvements

* Add password strength score (Weak / Medium / Strong)
* Hide password input using `getpass`
* Build GUI version
* Integrate with user authentication system

---

##  Acknowledgement

This project is part of my Python practice to improve validation logic and security-related concepts.

---

##  Contact

Feel free to connect or share feedback!
