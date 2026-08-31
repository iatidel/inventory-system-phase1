# Inventory System - Phase 5

Console-based Python application that manages inventory and processes sales transactions. Builds on Phase 4 by encrypting the binary storage files using symmetric (Fernet) encryption, so inventory and sales data are protected as well as persisted between application runs. Built as part of the Application Programming course (CCGC 5003) at Humber College.

## Features

- Menu-driven interface: add, display, search, sales, display_sales, end
- Add items with name, 5-character unique serial code, price, and quantity
- Validates serial code length and uniqueness before accepting an item
- Displays all inventory items in a formatted table (PrettyTable)
- Search for an item by serial code
- Process sales transactions: validates stock availability, reduces quantity, removes item when fully sold
- Records each transaction with a timestamp using datetime
- Displays full sales transaction history in a formatted table
- Encrypted binary storage using Fernet symmetric encryption:
  - key_file.dat stores the encryption key, generated once and reused on every run
  - encrypted_stock_file.dat stores the encrypted, pickled stock list
  - encrypted_sales_file.dat stores the encrypted, pickled sales transaction dictionary
  - Data is decrypted and loaded on startup, then re-encrypted and saved after every add or sale

## How to run

Install the dependencies first:

pip install -r requirements.txt

Then run:

python inventory_phase5.py

Follow the on-screen menu to add, display, search, sell, or view sales history. Type end to exit. Inventory and sales data will automatically persist, encrypted, to encrypted_stock_file.dat and encrypted_sales_file.dat between runs.

## Project structure

phase-5/
- inventory_phase5.py (Main application)
- requirements.txt (Dependencies - PrettyTable, cryptography)
- .gitignore
- README.md

## Author

Iatidel Akik
GitHub: https://github.com/iatidel
LinkedIn: https://www.linkedin.com/in/iatidelakik-cloud/

Part of the multi-phase Inventory System project.