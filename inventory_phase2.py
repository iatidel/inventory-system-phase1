"""
Application programming CCGC 5003   Summer 2026
Project_Lab02: Inventory System application Phase 02
Date: June 02nd, 2026
Developed by  (IATIDEL AKIK)

Description:
This program is phase-II of inventory system application. This application stores item
information and displays item information.The application is divided into number of functions.

The modified version of this application now runs menu options. Users may choose to
add an item, users may choose to display all items, users may select options to search
an item in the inventory, based on item serial code. Application ends when user chooses
option to end the application.

Functions:
    - author_info()                         : Displays developer name and student ID
    - display_company()                     : Display company name and separator
    - menu()                                : Displays menu options and reads user choice
    - read_item()                           : Reads item information from user
    - is_unique(item_serial_code, stock)    : Validates and checks uniqueness of serial code and number of charac
    - display_stock(stock)                  : Displays all items in stock using PrettyTable
    - search(stock)                         : Searches for an item by serial code
    - main()                                : Controls the flow of the application
==================================================================================================
"""

# Import shutil module to get terminal size dynamically
import shutil


# Import PrettyTable module to display data in table format
from prettytable import PrettyTable

def author_info ():
    """
    Function01: displays the Developer (Student) name and student ID
    Both are right-aligned based on the terminal width.
    Uses shutil to get the terminal size dynamically.
    Parameters: None
    Return: None
    """
    #Use shutil to get the terminal size dynamically
    size = shutil.get_terminal_size()
    column = size.columns

    # Student's name and ID
    name = "Name:\tIATIDEL AKIK"
    student_id = "Student ID:\tN10038365"

    #Print student's name and ID right-aligned
    print(f"{name:>{column}} ")
    print(f"{student_id:>{column}}")

    #Print separator line
    sep1 = '=' * column
    print(sep1)
##########################################################################


def display_company ():
     """
     Function02: Displays company name in the center and a separator line.
     Use shutil to get the terminal size dynamically.
     Parameters: None
     Returns: None
     """
     # Use shutil to get the terminal size dynamically
     size = shutil.get_terminal_size()
     column = size.columns

     # Company name centred
     company_name = " Quality Items & Services"
     print(f"{company_name:^{column}} ")

     # Print a short seperator line under the Company Name
     sep2 = '___' * 13
     print(sep2.center(column))

##########################################################################

def menu ():
    """
    Function03: Displays menu options and reads user choice.
    The choice is returned in upper case in order to handle case-insensitive input.
    Parameters: None
    Returns: my_option (string): the user's choice
    """
    # Menu options
    choices = """
    add:         to add inventory item
    display:     to display inventory items
    search:     to search for an item by serial code
    end:       to end the application
    """
    # Print menu options
    print(choices)

    # Read and return user's choice
    my_option = input ("Please enter your choice from the options:\t")
    return my_option.upper()

##########################################################################

def read_item ():
    """
    Function04: Reads item information from the user : Item name, Item price
    and the quantity of items available in the inventory.
    Item serial code is handled separately.
    Parameters: None
    Returns:
        item_name     (str)   : Name of the item
        item_price    (float) : Price of the item
        item_quantity (int)   : Quantity of the item
    """
    # Read item information from the user
    item_name = input("Enter item name - for item to be added to the stock:\t")
    item_price = float(input("Enter price of the item:\t$"))
    item_quantity = int(input("Enter quantity of the items to be stocked:\t"))

    #Return item information
    return item_name, item_price, item_quantity

######################################################################################

def is_unique (item_serial_code, stock):
    """
    Function05: validates and checks if the item serial code is unique.
    checks if the serial code is exactly 5 characters long.
    Parameters:
       item_serial_code (str)  : Item serial code
       stock            (list) : The nested list of all items in the inventory
    Returns:
        True  : if serial code is unique in the stock and exactly 5 characters
        False : if serial code is not unique in the stock or exactly 5 characters
    """
    # Check if the serial code is 5 characters
    if len(item_serial_code) != 5:
        return False

    # Check if the serial code already exists in the stock
    for each_item in stock:
        if each_item[1].upper() == item_serial_code.upper():
            return False

    # The serial code is valid and unique
    return True

#################################################################################

def display_stock (stock):
    """
    Function06: Displays all items in stock using PrettyTable
    Checks if stock is empty before displaying.
    Parameters:
          stock (list) : The nested list of all items in the inventory
    Returns: None
    """
    # Display author info and company name
    author_info()
    display_company ()

    # Separator
    print("#*#" * 30)

    # Display author info and company name again
    author_info()
    display_company()

    # Check if the stock is empty
    if len(stock) == 0:
        print ("At this time, stock is empty .. .. ..")
        return

    # Create the Pretty Table and set the headings
    headings = ["Item Name" , "Item Serial Code" , "Item Price" , "Item Quantity"]
    table = PrettyTable()
    table.field_names = headings

    # Add each item as a row
    for each_item in stock:
        table.add_row([each_item[0], each_item[1], "$%.2f" % each_item[2], each_item[3]])

    # Print the table
    print(table)

###########################################################################################

def search (stock):
    """
    Function07: Searches for item in the stock using item serial code
    Display the item if found in  a table format using PrettyTable.
    Parameters:
           stock (list) : The nested list of all items in the inventory
    Returns: None
    """
    # Check if stock is empty
    if len(stock) == 0:
        print("Stock has no items - empty stock .... Cannot search an empty stock")
        return

    # Read serial code to search
    search_code = input("Please enter the Item Serial Code to search an item:\t")

    # Check if serial code is valid
    if len(search_code) != 5:
        print("Item is not available in stock")
        return

    # Create Pretty Table
    headings = ["Item Name", "Item Serial Code", "Item Price", "Item Quantity"]
    table = PrettyTable()
    table.field_names = headings

    # Loop through the stock to find the item
    found = False
    temp_found =[]
    for each_item in stock:
        if each_item[1].upper() == search_code.upper():
            # Item Found
            # Display author info, company name and table headings
            found = True
            temp_found = each_item
            author_info()
            display_company ()
            table.add_row([temp_found[0], temp_found[1], "$%.2f" % temp_found[2], temp_found[3]])
            print(table)
            return

    # Item is not found
    if found == False:
        print("Item is not available in stock")

######################################################################################################

def main():
    """
    Main function: Controls the flow of the application.
    Creates empty stock list and runs the menu loop.
    Calls appropriate functions for each choice.
    Parameters: None
    Returns: None
    """
    # Create empty stock list
    stock = []

    # Display author info at the start of the application
    author_info()

    # Start the menu loop
    choice = "Continue"
    while choice.upper() != "END":

        # Display menu and get user's choice
        choice = menu()

        # Add item to stock
        if choice.upper() == "ADD":
            author_info()
            display_company()


            # Read item information
            item_name, item_price, item_quantity = read_item()

            # Keep asking until a valid unique serial code is entered
            item_serial_code = input ("Enter 5-character item serial code - for the item to be added to the stock:\t")
            while not (is_unique(item_serial_code, stock)):
                item_serial_code = input ("Enter 5-character item serial code - for the item to be added to the stock:\t")

            # Save item in a list and append to stock
            temp_item = []
            temp_item.append(item_name)
            temp_item.append(item_serial_code)
            temp_item.append(item_price)
            temp_item.append(item_quantity)
            stock.append(temp_item)

        # Display all items in stock
        elif choice.upper() == "DISPLAY":
            display_stock(stock)

        # Search for an item in stock
        elif choice.upper() == "SEARCH":
            search(stock)

        # End the application
        elif choice.upper() == "END":
            print("Thank you - Ending application now .. .. ..")
            break

        # Invalid choice
        else:
            print("Enter valid choice .. ... from the options '[add, display, search, end]'")
            continue

main()