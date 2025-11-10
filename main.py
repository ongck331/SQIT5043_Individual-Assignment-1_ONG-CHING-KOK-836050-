"""
main .py for SQIT5043_Individual Assignment 1
Malaysia Tax Input Program (CLI)
Author: ONG CHING KOK 836050
"""

from functions import verify_user, calculate_tax, save_to_csv, read_from_csv
import pandas as pd
import os

CSV_FILENAME = "tax_records.csv"

def register_user ():
    print ("===Registration ===")
    while True:
        ic=input("Enter your IC number (12 digit):").strip() #strip use to removed spaces
        if len(ic) == 12 and ic.isdigit(): #if length is equal to 12 and is digit
            break
        print("Invalid IC. Please enter exactly 12-digits.")

    while True:
        pwd=input ("Create a password (enter last 4-digits of your IC):").strip()
        if pwd == ic[-4:]:
            print("Password successfully set up.")
            break
        print("Password must macth the last 4-digit of your IC. Please try again.")

    #Save credentials to a simple local file for this assginment
    creds_file = "users.txt"
    with open(creds_file,"a") as f: # use a to append new users instead of w replacing.
        f.write(f"{ic},{pwd}\n") #\n is new line, each record will written on its own line.
    print ("Registration complete. Please login to continue.")

def login_user():
    creds_file = "users.txt"
    #If no file or file empty then ask user to register
    if not os.path.exists(creds_file) or os.path.getsize("users.txt")==0:
        print ("No registered user found. Please register first.")
        register_user() 
        return None # stop login and return to main ()
    
    print("===Login===")
    attempts=0
    while attempts < 3:
        user_ic=input("Enter your IC (12-digits):").strip()
        if len(user_ic) != 12 or not user_ic.isdigit():
            print("Invalid IC format. Please enter exactly 12 digits.")
            attempts +=1
            continue 

        password = input("Enter password (last 4 digits of IC):").strip()

        if verify_user(user_ic,password):
            print("Login successfull")
            return user_ic
        else:
            print("Invalid credentials. Try again.")
            attempts +=1
    print("Too many failed attempts. Exiting.")
    print("You may need to register first")
    register_user() #redivert to registration
    return None

def input_financials():
    while True:
        try:
            income = float(input("Enter your annual income (RM):").strip())
            if income < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid non-negativ numeric income.")

    #Prompt user for tax reliefs. For simplicity, ask total relief amount.
    while True:
        try:
            relief=float(input("Enter you total tax relief amout:").strip())
            if relief < 0:
                raise ValueError
            break
        except ValueError:
            print("Please enter a valid non-negative numeric tax relief amount.")

    return income, relief

def main():
    print("=== Malaysian Tax Input Program (SQIT5043)===")

    while True:
        print ("\n Main Menu:")
        print ("1. Register")
        print ("2. Login")
        print ("3. Exit")

        choice = input ("Choose an option (1-3):").strip()
    
        if choice == "1":
            register_user ()
        elif choice == "2":
            user_ic=login_user()
            if user_ic is not None:
                while True: #true if login succcesful
                    print("\nOptions:")
                    print("1. Calculate tax and save record")
                    print("2. View and saved tax records")
                    print("3.Exit")
                    option = input("Choose an options (1-3):").strip()
                    if option == "1":
                        income, relief =input_financials()
                        tax_payable, chargeable_income = calculate_tax(income, relief)
                        print(f"Chargeable income: RM{chargeable_income:,.2f}")
                        print(f"Tax payable: RM{tax_payable:,.2f}")
                        #Save to CSV
                        row = {
                            "IC": user_ic,
                            "Income": income,
                            "TaxRelief": relief,
                            "ChargeableIncome":chargeable_income,
                            "TaxPayable": tax_payable
                        }
                        save_to_csv(row,CSV_FILENAME)
                        print(f"Record saved to {CSV_FILENAME}.")
                    elif option == "2":
                        df = read_from_csv(CSV_FILENAME)
                        if df is None or df.empty:
                            print("No records found.")
                        else:
                            print ("\nSaved Tax Records:")
                            print(df.to_string(index=False))
                    elif option== "3":
                        print("Logged out. Returning to main menu...")
                        break
                    else:
                        print("Invalid option. Choose 1,2 or 3.")
        elif choice == "3":
            print ("Exiting. GoodBye!")
            break
        else:
            print("Invalid choice. Please ennter 1,2 or 3 ")

if __name__ == "__main__":
    main()


                         