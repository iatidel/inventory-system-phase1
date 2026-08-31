# Inventory System - Phase 4

Console-based Python application that manages inventory and processes sales transactions. Builds on Phase 3 by adding binary file storage (via pickle) so inventory and sales data persist between application runs. Built as part of the Application Programming course (CCGC 5003) at Humber College.

## Features

- Menu-driven interface: add, display, search, sales, display_sales, end
- Add items with name, 5-character unique serial code, price, and quantity
- Validates serial code length and uniqueness before accepting an item
- Displays all inventory items in a formatted table (PrettyTable)
- Search for an item by serial code
- Process sales transactions: validates stock availability, reduces quantity, removes item when fully sold
- Records each transaction with a timestamp using datetime
- Displays full sales transaction history in a formatted table
- **New in Phase 4:** Persistent binary storage using pickle
  - `inventory.dat` stores the stock list
  - `sales.dat` stores the sales transaction dictionary
  - On startup, existing data is loaded from these files if present
  - Both files are re-written automatically whenever an item is added or a sale is processed
  - Final save of both files occurs when the application ends

## How to run

Install the dependency first:

pip install -r requirements.txt

Then run:

python inventory_phase4.py

Follow the on-screen menu to add, display, search, sell, or view sales history. Type end to exit. Inventory and sales data will automatically persist to `inventory.dat` and `sales.dat` between runs.

## Project structure

phase-4/
- inventory_phase4.py (Main application)
- requirements.txt (Dependencies - PrettyTable)
- .gitignore
- README.md

## Author

Iatidel Akik
GitHub: https://github.com/iatidel
LinkedIn: https://www.linkedin.com/in/iatidelakik-cloud/

Part of the multi-phase Inventory System project.