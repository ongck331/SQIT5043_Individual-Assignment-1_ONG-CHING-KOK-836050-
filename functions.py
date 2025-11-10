"""
functions.py for SQIT5043 - Individual Assignment 1
Contains: verify_user, calculate_tax, save_to_csv, read_from_csv
"""
import pandas as pd
import os

def verify_user (ic_number: str, password: str) -> bool:
    """"
    Verify the user's IC and possword if exist in users.txt.
    """
    creds_file = "users.txt"
    if not os.path.exists(creds_file):
       return False
    
    with open(creds_file,"r") as f:
       for line in f:
          line=line.strip()
          if not line:
             continue
          stored_ic,stored_pwd=line.split(",")
          #remove possible whitespace around both parts
          stored_ic= stored_ic.strip()
          stored_pwd=stored_pwd.strip()
         
          if ic_number == stored_ic and password == stored_pwd:
             return True
    return False

def calculate_tax (income: float, tax_relief: float):
    if income <0 or tax_relief <0:
       raise ValueError ("Income and tax relief cannot be negative.")
    """
    Calculate Malaysian tax payable using progressive tax rates (YA 2024/2025 structure).
     Return (tax_payable, chargeable_income.
    Note: Tax rate are taken from LHDN public tables for YA 2024 (0% to 30% progrssive).
    """
    try:
      income = float (income)
      tax_relief= float (tax_relief)
    except (TypeError, ValueError):
      raise ValueError ("Income and tax_relief must be numeric.")
    
    #Compute chargeable income
    chargeable = income - tax_relief
    if chargeable <= 0:
       return 0.0,0.0
    
    #Define progressive tax brackt (upper bound and marginal rate)
    # Source: LHDN tax tables (YA 2024) - use responsibly and check updates before submission
    brackets = [
       (5000,0.0),
       (20000,0.01),
       (35000,0.03),
       (50000,0.06),
       (70000,0.11),
       (100000,0.19),
       (400000,0.25),
       (600000,.26),
       (200000,0.28),
       (float("inf"),0.30)
    ]

    #Convert brackets to ranges (lower, upper, rate)
    ranges = []
    lower =0.0
    for upper,rate in brackets:
        ranges.append ((lower+1 if lower >0 else 0, upper, rate))
        lower = upper

    tax = 0.0
    remaining = chargeable
    for low, up, rate in ranges:
       if chargeable <= low:
          break
       taxable_amount = min (chargeable, up) - low
       if taxable_amount>0:
          tax_segment = taxable_amount * rate
          tax+= tax_segment
    return round (tax,2), round (chargeable,2)

def save_to_csv (data: dict, filename: str):
    """
    Save a single record (data dict) to CSV using pandas. If file does not exisst, create it with header
    Expected keys: IC, Income, TaxRelief, ChargeableIncome, TaxPayable
    """
    df_new= pd.DataFrame([data])
    if not os.path.exists(filename):
      df_new.to_csv(filename, index=False)
    else:
       df_new.to_csv(filename, mode='a', header=False, index= False)

def read_from_csv (filename: str):
    """
    Read CSV and return pandas DataFrame. If file does not exist, return None
    """
    if not os.path.exists (filename):
       return None
    df=pd.read_csv(filename)
    return df
          
   

