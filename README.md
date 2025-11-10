# SQIT5043 - Individual Assignment 1
## Malaysian Tax Input Program (Python)

### Files included
- `main.py` - Main program (command-line interface)
- `functions.py` - Helper functions (verify_user, calculate_tax, save_to_csv, read_from_csv)
- `tax_records.csv` - (generated after running the program)
- `README.md` - This file

### Usage
1. Ensure you have Python 3.8+ installed.
2. Install required package:
   ```bash
   pip install pandas
   ```
3. Run the program:
   ```bash
   python main.py
   ```
4. Follow on-screen prompts to register/login, input income and relief, compute tax, and save records.

### Notes on tax rates
The `calculate_tax` function uses a progressive tax structure consistent with Malaysian YA 2024/2025 public tables. Always verify rates with LHDN (https://www.hasil.gov.my) before final submission.
