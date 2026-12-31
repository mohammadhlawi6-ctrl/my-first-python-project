# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 04:16:14 2026

@author: User
"""

import re
def check_password_strength(password):
    score = 0
    feedback = []
    
    
    if len(password) >=12:
        score += 2
    elif len(password) >=8:
        score += 1
    else:
        feedback.append("use at least 8 characters (12+ recommended).")
        
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")
        
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a=z).")
        
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add least one digit (0-9).")
    
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add least one special character.")
        
    print("\n--- Result ---")
    if score >= 6:
        print("Strength: Very Strong")
    elif score >= 4:
        print("Strength: Medium")
    else:
        print("Strength: Weak")
        
    if feedback:
        print("\nSuggestions:")
        for tip in feedback:
            print("-", tip)
            
            
if __name__ == "__main__":
    user_password = input("Enter password to check: ")
    check_password_strength(user_password)
    
             
    