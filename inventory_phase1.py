"""
Application programming CCGC 5003   Summer 2026
Project_Lab01: Inventory System application Phase 01
Date: May 22nd, 2026
Developed by  (IATIDEL AKIK)

Description:
This program is phase-I of inventory system application. This application stores item
information and displays item information.The application is divided into number of functions.
==================================================================================================
"""

def author_info ():
    """
    Function01: displays the Developer (Student) name and student ID
    Both are right-aligned within an 120 character wide terminal
    Parameters:
              student_name (str): Developer's full name
              student_id (str): Developer's student ID
    """

    student_name = "Name:\tIATIDEL AKIK"
    student_id = "Student ID:\tHumber College"
    print(student_name.rjust(120))
    print(student_id.rjust(120))



def read_item_info ():
    """
    Function02: Read items information from the user
    Each item stored in a proper data type
    :return:
            item_name (str): Item name
            item_code (str): Item serial code
            item_price (float): Item price
            item_quantity (int): Item quantity
    """
    item_name = input("Enter item name:\t")
    item_code = input("Enter item serial code:\t")
    item_price = float(input("Enter price per item:\t$"))
    item_quantity = int(input("Enter item quantity:\t"))

    return item_name, item_code, item_price, item_quantity

def display_item_info (item_name, item_code, item_price, item_quantity):
    """
    Function03:displays item information in a tabular format
    with headings and right aligned values
    Business Name:"Quality Items & Services" displays in the center
     Parameters:
                item_name   (str)   : Name of the item
                item_code (str)   : Item serial code
                item_price(float) : Price of the item
                item_quantity(int)   : Quantity of the item in stock
    """
    #Business title
    separator = "*#" * 60
    short_separator = "*#" * 14
    print(separator)
    print("Quality Items & Services".center(120))
    print(short_separator.center(120))

    #For the price, we took only two digits after decimal point
    item_price_str ="$%.2f" % item_price

    #Table Heading
    print(f"{'Item Name':<30}{'Item Serial Code':<30}{'Item Price':<30}{'Item Quantity':<30}")
    print()
    # Item data row
    print(f"{item_name:<30}{item_code:<30}{item_price_str:<30}{item_quantity:<30}")

def main_function():
    """
    Main function: controls the flow of the application.
    1. Displays developer information
    2. Reads item information from the user
    3. Stores values in correct data types
    4. Displays item information in tabular format
    Parameters: None
    Returns:    None
    """
    # Step 1: Display developer information
    author_info()

    # Step 2: Read item data and save each one in its correct data type
    item_name, item_code, item_price, item_quantity = read_item_info()
    print("*#"*60)

    # step 3: Display again developer information before the table
    author_info()

    # Step 4: Display item information in tabular format
    display_item_info(item_name, item_code, item_price, item_quantity)

main_function()



