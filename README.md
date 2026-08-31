# Inventory System - Phase 2

Console-based Python application that manages an inventory through a menu-driven interface. Builds on Phase 1 by adding persistent in-memory storage, a search feature, input validation, and formatted table output using PrettyTable. Built as part of the Application Programming course (CCGC 5003) at Humber College.

## Features

- Menu-driven interface: add, display, search, end
- Add items with name, 5-character unique serial code, price, and quantity
- Validates serial code length and uniqueness before accepting an item
- Displays all inventory items in a formatted table (PrettyTable)
- Search for an item by serial code
- Dynamic terminal-width formatting for headers and separators

## How to run

Install the dependency first:

pip install -r requirements.txt

Then run:

python inventory_phase2.py

Follow the on-screen menu to add, display, or search inventory items. Type end to exit.

## Project structure

phase-2/
- inventory_phase2.py (Main application)
- requirements.txt (Dependencies - PrettyTable)
- .gitignore
- README.md

## Author

Iatidel Akik
GitHub: https://github.com/iatidel
LinkedIn: https://www.linkedin.com/in/iatidelakik-cloud/

Part of the multi-phase Inventory System project.