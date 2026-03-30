'''
Task 5: Password Strength Checker 
Explanation: 
• Ask user to input a password 
• Check for: 
o Minimum length 
o At least 1 number, 1 special character, 1 uppercase letter 
• Print "Strong" or "Weak" 
Learn: String manipulation and re (regex) module.
'''

import re

# Ask user for password
password = input("Enter your password: ")

# Conditions
length_check = len(password) >= 8
digit_check = re.search(r"\d", password)
uppercase_check = re.search(r"[A-Z]", password)
special_char_check = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)

# Check strength
if length_check and digit_check and uppercase_check and special_char_check:
    print("Strong Password ✅")
else:
    print("Weak Password ❌")