"""
Application programming CCGC 5003   Summer 2026
Project_Lab04: Inventory System application Phase 04
Date: June 16th, 2026
Developed by  (IATIDEL AKIK, Student ID: N10038365)

Description:
This program is phase-IV of inventory system application. This application stores item
information and displays item information. The application is divided into number of functions.

The modified version of this application now adds binary file storage to keep inventory
 and sales transaction information available after each application restart.
At the start of the application, if the file exist and contain data, the data is
loaded into 'stock' and 'sales_transaction'. Every time an item is added or a sale is
processed, both files are re-written so the current state is always saved.


Binary files:
    - inventory.dat : stores the 'stock' list using pickle
    - sales.dat     : stores the 'sales_transaction' dictionary using pickle

Functions:
    - author_info()                                          : Displays developer name and student ID
    - display_company()                                      : Display company name and separator line
    - menu()                                                  : Displays menu options and reads user choice
    - read_item()                                             : Reads item information from user
    - is_unique(item_serial_code, stock)                      : Validates and checks uniqueness of serial code and number of characters
    - display_stock(stock)                                    : Displays all items in stock using PrettyTable
    - search(stock)                                           : Searches for an item by serial code
    - sales_transactions(stock, sales_transaction, ...)       : Processes sales transactions
    - display_sales_transactions(sales_transaction)           : Displays all sales transactions
    - save_inventory_information(inventory_file, stock)       : Saves stock list to a binary file
    - save_sales_transaction(sales_transaction_file, ...)     : Saves sales_transaction dict to a binary file
    - main()                                                  : Controls the flow of the application
=======================================================================================================================================

"""
# Import shutil module to get terminal size dynamically
import shutil

# Import PrettyTable module to display data in table format
from prettytable import PrettyTable

# Import datetime module to get current date and time
from datetime import datetime

# Import pickle module to save and load Python objects in binary files
import pickle

# Import os module to get file size
import os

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

####################################################################################

def display_company():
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

###################################################################################

def menu():
    """
    Function03: Displays menu options and reads user choice.
    The choice is returned in upper case in order to handle case-insensitive input.
    Updated in Phase 03 to include sales and display_sales options.
    Parameters: None
    Returns:
        my_option (str): the user's menu choice in uppercase
    """
    # Menu options
    choices = """
    add:             to add inventory item
    display:         to display inventory items
    search:          to search an item by item serial code
    sales:           to process sales transaction
    display_sales:   to display sales transactions
    end:             to end application
    """
    # Print menu options
    print(choices)

    # Read and return user's choice
    my_option = input("Please enter your choice from the options:\t")
    return my_option.upper()

###################################################################################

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

####################################################################################

def is_unique (item_serial_code, stock):
    """
    Function05: validates and checks if the item serial code does not exist in the stock.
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

#####################################################################################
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

#############################################################################################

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

def sales_transactions(stock,sales_transaction, inventory_file, sales_transaction_file):
    """
    Function08: Processes sales transactions from the inventory.
    Checks all conditions before processing the sales.
    Updates the stock quantity after processing the sales.
    Removes item from stock if all items are sold.
    Records the transaction date and time in the sales dictionary.
    Once a sale is processed, both the modified stock list and
    the updated sales_transaction dictionary are stored in their binary files
    (inventory.dat and sales.dat) through calls to save_inventory_information()
    and save_sales_transaction().
    Parameters:
         stock (list): the nested list of all items
         sales_transaction (dict): the dictionary containing all sales transactions
         inventory_file (str) : name of the binary file used to store the stock
         sales_transaction_file (str) : name of the binary file used to store sales transactions
    Returns: None
    """

    # Display author info and company name
    author_info()
    display_company ()

    # Display separator
    print("*#" * 40)

    # Check if stock is empty
    if len(stock) == 0:
        print("Stock has no items - empty stock .... Cannot sales an empty stock")
        return

    # Get customer input
    item_serial_code = input("Enter the item serial code of the item to purchase:\t")
    quantity_to_sell = int(input("Enter quantity to purchase:\t"))

    # Check if item exists in stock
    found = False
    for each_item in stock:
        if each_item[1].upper() == item_serial_code.upper():
            found = True

            # Check if quantity requested is more than the quantity in the stock
            if quantity_to_sell > each_item[3]:
                print("Not enough quantity in stock, sales will not go through - please try later")
                return

            # Process sales
            each_item[3] = each_item[3] - quantity_to_sell

            # Label transaction with current date and time
            transaction_time = datetime.now().strftime("%#d-%#m-%Y %H:%M:%S")

            # Save transacion in sales_transaction (dictionary)
            sales_transaction[item_serial_code] = [transaction_time, each_item[0], each_item[1], each_item[2], quantity_to_sell]
            # If all times are sold, remove the item from stock
            if each_item[3] == 0:
                stock.remove(each_item)

            print("=" * 80)

            # Save updated stock and sales_transaction to their binary files
            save_inventory_information(inventory_file, stock)
            save_sales_transaction(sales_transaction_file, sales_transaction)

            # Show the updated file sizes after saving
            print(f"{inventory_file} size: {os.path.getsize(inventory_file)} bytes")
            print(f"{sales_transaction_file} size: {os.path.getsize(sales_transaction_file)} bytes")
            return

    # Item not found in stock
    if found == False :
        print(f"The item with item_serial_code, {item_serial_code} is not in stock")

#######################################################################################################

def display_sales_transactions(sales_transaction):
    """
    Function09: Displays all sales transaction in table format using PrettyTable.
    Checks if there are no sales transactions before displaying.
    Parameters:
           sales_transaction (dict): the dictionary containing all sales transactions
    Returns: None
    """

    # Display author info and company name
    author_info()
    display_company ()

    # Display separator
    print("*#" * 40)

    # Check if there is no sales transactions
    if len(sales_transaction) == 0:
        print("No sales transactions completed so far.. .. ..")
        print("There have been no sales transactions yet!")
        return

    # Create PrettyTable
    headings2 = ["Transaction date-time", "Item Name", "Item Serial Code", "Item Price", "Item Quantity"]
    table = PrettyTable()
    table.field_names = headings2

    # Add each transaction as a row to the dictionary
    for key in sales_transaction.keys():
        transaction = sales_transaction[key]
        table.add_row([transaction[0], transaction[1], transaction[2], "$%.2f" % transaction[3], transaction[4]])

    # Print the table
    print(table)

##########################################################################################################

def save_inventory_information(inventory_file, stock):
    """
    Function10: Saves the current stock (list of inventory items) to a binary
    file using pickle. The file is opened in write-binary mode, so the file's
    previous contents are overwritten with the current stock data.
    Parameters:
         inventory_file (str)  : name of the binary file (e.g. "inventory.dat")
         stock          (list) : the nested list of all items in the inventory
    Returns: None
    """
    # Open the file in write-binary mode ('wb') - overwrites old content
    with open(inventory_file, 'wb') as file:
        #write the Python list object directly as bytes
        pickle.dump(stock, file)

##############################################################################################################

def save_sales_transaction(sales_transaction_file, sales_transaction):
    """
    Function 11: saves the current sales transaction to a binary file using pickle.
    The file is opened in write-binary mode, so the file's previous contents are overwritten
    with the current sales transaction.
    Parameters:
         sales_transaction_file (str)  : name of the binary file (e.g. "sales.dat")
         sales_transaction     (dict) : the dictionary of all sales
    Returns: None
    """
    #open the file in wb mode / overwrite old content
    with open(sales_transaction_file, 'wb') as file:
        #write the python dictionary object directly as bytes
        pickle.dump(sales_transaction, file)

##############################################################################################################

def main():
    """
    Main function: Controls the flow of the application.
    Creates empty stock list and empty sales transactions dictionary.
    Loads saved data from binary files, then runs the menu loop and calls
    appropriate functions.
    1. Loads stock from inventory.dat (if it exists and has data)
    2. Loads sales_transaction from sales.dat (if it exists and has data)
    3. Displays menu options
    4. Reads user choice
    5. Calls read_item() to read item information
    6. Calls is_unique() to validate serial code
    7. Saves item in stock list and calls save_inventory_information() to update inventory.dat
    8. Calls display_stock() to display all items
    9. Calls search() to search for an item
    10. Calls sales_transactions() to process sales and update both binary files
    11. Calls display_sales_transactions() to display sales
    12. Saves stock and sales_transaction one final time before ending
    Parameters: None
    Returns: None
    """

    # Create empty stock list and empty sales transaction dictionary
    stock = []
    sales_transaction = {}

    #Name of the binary files used to store stock
    inventory_file = "inventory.dat"

    #Name of the binary file used to store sale transactions
    sales_transaction_file = "sales.dat"

    # Load inventory data if the file exist and has data
    if os.path.exists(inventory_file) and os.path.getsize(inventory_file) > 0:

        # Use 'rb' mode to read the pickled bytes
        with open(inventory_file, 'rb') as file:
            stock = pickle.load(file)

    # Load sales transaction data if the file exists and has data
    if os.path.exists(sales_transaction_file) and os.path.getsize(sales_transaction_file) > 0:

        # Use 'rb' mode to read the pickled bytes
        with open(sales_transaction_file, 'rb') as file:
            sales_transaction = pickle.load(file)

    # Display author info
    author_info()

    # Start the menu loop
    choice = "Continue"
    while choice.upper() != "END":

        # Display menu anf get user's choice
        choice = menu()

        # Add item to stock
        if choice.upper() == "ADD":
            author_info()
            display_company()

            # Read item information
            item_name, item_price, item_quantity = read_item()

            # Keep asking until a valid unique serial code is entered
            item_serial_code = input("Enter 5-character item serial code - for the item to be added to the stock:\t")
            while not (is_unique(item_serial_code, stock)):
                item_serial_code = input(
                    "Enter 5-character item serial code - for the item to be added to the stock:\t")

            # Save item in a list and append to stock
            temp_item = []
            temp_item.append(item_name)
            temp_item.append(item_serial_code)
            temp_item.append(item_price)
            temp_item.append(item_quantity)
            stock.append(temp_item)

            # Save updated stock to inventory.dat after adding the new item
            save_inventory_information(inventory_file, stock)
            print(f"{inventory_file} size: {os.path.getsize(inventory_file)} bytes")

        # Display all items in stock
        elif choice.upper() == "DISPLAY":
            display_stock(stock)

        # Search for an item in stock
        elif choice.upper() == "SEARCH":
            search(stock)

        # Process sales transaction
        elif choice.upper() == "SALES":
            sales_transactions(stock, sales_transaction, inventory_file, sales_transaction_file)

        # Display all sales transactions
        elif choice.upper() == "DISPLAY_SALES":
            display_sales_transactions(sales_transaction)

        # End the application
        elif choice.upper() == "END":

            # Save current state one final time before ending
            save_inventory_information(inventory_file, stock)
            save_sales_transaction(sales_transaction_file, sales_transaction)

            print("Thank you - Ending application now .. .. ..")
            break

        # Invalid choice
        else:
            print("Enter valid choice .. ... from the options '[add, display, search, sales, display_sales]'")
            continue

main()