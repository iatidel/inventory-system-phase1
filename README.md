# Inventory System - Phase 3

Console-based Python application that manages inventory and processes sales transactions. Builds on Phase 2 by adding a sales workflow that reduces stock quantities, removes sold-out items, and logs a timestamped transaction history. Built as part of the Application Programming course (CCGC 5003) at Humber College.

## Features

- Menu-driven interface: add, display, search, sales, display_sales, end
- Add items with name, 5-character unique serial code, price, and quantity
- Validates serial code length and uniqueness before accepting an item
- Displays all inventory items in a formatted table (PrettyTable)
- Search for an item by serial code
- Process sales transactions: validates stock availability, reduces quantity, removes item when fully sold
- Records each transaction with a timestamp using datetime
- Displays full sales transaction history in a formatted table

## How to run

Install the dependency first:

pip install -r requirements.txt

Then run:

python inventory_phase3.py

Follow the on-screen menu to add, display, search, sell, or view sales history. Type end to exit.

## Project structure

phase-3/
- inventory_phase3.py (Main application)
- requirements.txt (Dependencies - PrettyTable)
- .gitignore
- README.md

## Author

Iatidel Akik
GitHub: https://github.com/iatidel
LinkedIn: https://www.linkedin.com/in/iatidelakik-cloud/

Part of the multi-phase Inventory System project.