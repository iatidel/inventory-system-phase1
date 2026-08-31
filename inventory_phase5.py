"""
Application programming CCGC 5003   Summer 2026
Project_Lab05: Inventory System application Phase 05
Date: June 23rd, 2026
Developed by  (IATIDEL AKIK, Student ID: N10038365)

Description:
This program is phase-V of inventory system application. This application stores item
information and displays item information. The application is divided into number of functions.

The modified version of this application now adds encrypted binary file storage to keep
inventory and sales transaction information available, and protected, after each application
restart. A symmetric encryption key (Fernet) is generated the first time the application runs
and saved in 'key_file.dat'. On every later run, that same key is read back from the file so
previously encrypted data can be decrypted.

At the start of the application, the key is loaded (or created), then the encrypted stock and
sales transaction files are checked. If they contain data, the data is decrypted and loaded into
'stock' and 'sales_transaction'. Every time an item is added or a sale is processed, both files
are re-encrypted and re-written so the current state is always saved securely.

Binary files:
    - key_file.dat               : stores the Fernet encryption key (raw bytes)
    - encrypted_stock_file.dat   : stores the encrypted, pickled 'stock' list
    - encrypted_sales_file.dat   : stores the encrypted, pickled 'sales_transaction' dictionary

Functions:
    - author_info()                                                  : Displays developer name and student ID
    - display_company()                                              : Display company name and separator line
    - menu()                                                          : Displays menu options and reads user choice
    - read_item()                                                     : Reads item information from user
    - is_unique(item_serial_code, stock)                              : Validates and checks uniqueness of serial code and number of characters
    - display_stock(stock, enc_stock_file)                            : Displays all items in stock using PrettyTable
    - search(stock)                                                   : Searches for an item by serial code
    - sales_transactions(stock, sales_transaction, key, ...)          : Processes sales transactions
    - display_sales_transactions(sales_transaction, enc_sales_file)   : Displays all sales transactions
    - encrypt_and_save_stock(key, stock, enc_stock_file)              : Encrypts and saves the stock list to a binary file
    - encrypt_and_save_sales_transaction(key, sales_transaction, ...) : Encrypts and saves the sales_transaction dict to a binary file
    - decrypt_and_return_stock(key, enc_stock_file)                   : Decrypts and returns the stock list from a binary file
    - decrypt_and_return_sales_transactions(key, enc_sales_file)      : Decrypts and returns the sales_transaction dict from a binary file
    - main()                                                          : Controls the flow of the application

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

# Import Fernet from the cryptography module to generate keys and encrypt/decrypt data
from cryptography.fernet import Fernet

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

########################################################################################################################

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

########################################################################################################################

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

########################################################################################################################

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

########################################################################################################################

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

#######################################################################################################################
def display_stock (stock, enc_stock_file):
    """
    Function06: Displays all items in stock using PrettyTable
    Checks if stock is empty before displaying.
    Parameters:
          stock (list)          : The nested list of all items in the inventory
          enc_stock_file (str)  : name of the binary file storing the encrypted stock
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

    # Display the size of the encrypted stock file, if it exists
    if os.path.exists(enc_stock_file):
        print(f"The size of inventory/stock encrypted file is:\t{os.path.getsize(enc_stock_file)} bytes")

#######################################################################################################################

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

#######################################################################################################################

def sales_transactions(stock, sales_transaction, key, enc_stock_file, enc_sales_file):
    """
    Function 08: Processes sales transactions from the inventory.
    Checks all conditions before processing the sales.
    Updates the stock quantity after processing the sales.
    Removes item from stock if all items are sold.
    Records the transaction date and time in the sales dictionary.
    Once a sale is processed, both the modified stock list and the updated
    sales_transaction dictionary are encrypted and stored in their binary files
    (encrypted_stock_file.dat and encrypted_sales_file.dat) through calls to
    encrypt_and_save_stock() and encrypt_and_save_sales_transaction().
    Parameters:
         stock              (list) : the nested list of all items
         sales_transaction  (dict) : the dictionary containing all sales transactions
         key                (bytes): the Fernet encryption key
         enc_stock_file     (str)  : name of the binary file used to store the encrypted stock
         enc_sales_file     (str)  : name of the binary file used to store encrypted sales transactions
    Returns: None
    """

    # Display author info and company name
    author_info()
    display_company()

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

            # Save transaction in sales_transaction (dictionary)
            sales_transaction[item_serial_code] = [transaction_time, each_item[0], each_item[1], each_item[2], quantity_to_sell]

            # If all items are sold, remove the item from stock
            if each_item[3] == 0:
                stock.remove(each_item)

            print("=" * 80)

            # Encrypt and save updated stock and sales_transaction to their binary files
            encrypt_and_save_stock(key, stock, enc_stock_file)
            encrypt_and_save_sales_transaction(key, sales_transaction, enc_sales_file)

            # Show the updated encrypted file sizes after saving
            print(f"The size of inventory/stock encrypted file is:\t{os.path.getsize(enc_stock_file)} bytes")
            print(f"The size of sales transaction encrypted file is:\t{os.path.getsize(enc_sales_file)} bytes")
            return

    # Item not found in stock
    if found == False:
        print(f"The item with item_serial_code, {item_serial_code} is not in stock")

#######################################################################################################

def display_sales_transactions(sales_transaction , enc_sales_file):
    """
    Function09: Displays all sales transaction in table format using PrettyTable.
    Checks if there are no sales transactions before displaying.
    Parameters:
           sales_transaction (dict): the dictionary containing all sales transactions
           enc_sales_file    (str) : name of the binary file storing the encrypted sales transactions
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

    # Display the size of the encrypted sales transaction file, if it exists
    if os.path.exists(enc_sales_file):
        print(f"The size of sales transaction encrypted file is:\t{os.path.getsize(enc_sales_file)} bytes")

##########################################################################################################

def encrypt_and_save_stock(key, stock, enc_stock_file):
    """
    Function 10: Encrypts the stock (inventory) list and saves it to a binary file.
    The stock list is first converted into bytes using pickle, then those bytes
    are encrypted using the Fernet encryption key. The file is opened in
    write-binary mode, so previous contents are overwritten with the current
    encrypted stock data, even if stock is currently empty, so the file always reflects current
    state. After writing, the file is checked to confirm it was saved correctly;
    a warning is printed only if something went wrong
    Parameters:
         key            (bytes) : the Fernet encryption key
         stock          (list)  : the nested list of all items in the inventory
         enc_stock_file (str)   : name of the binary file used to store the encrypted stock
    Returns: None
    """
    # Create a Fernet object using the encryption key
    fernet = Fernet(key)

    # Convert the stock list into bytes using pickle
    pickled_stock = pickle.dumps(stock)

    # Encrypt the pickled bytes
    encrypted_stock = fernet.encrypt(pickled_stock)

    # Open the file in write-binary mode ('wb') - overwrites old content
    with open(enc_stock_file, 'wb') as file:
        # Write the encrypted bytes to the file
        file.write(encrypted_stock)

    #Check that the file actually exists on disk after writing
    if not os.path.exists(enc_stock_file):
        print("Warning: stock file was not saved correctly.")


##############################################################################################################

def encrypt_and_save_sales_transaction(key, sales_transaction, enc_sales_file):
    """
    Function 11: Encrypts the sales_transaction dictionary and saves it to a binary file.
    The sales_transaction dictionary is first converted into bytes using pickle, then
    those bytes are encrypted using the Fernet encryption key. The file is opened in
    write-binary mode, so previous contents are overwritten with the current
    encrypted sales transaction data, even if it is currently empty, so the file
    always reflects current state. After writing, the file is checked to confirm it was saved correctly;
    a warning is printed only if something went wrong.
    Parameters:
         key                (bytes) : the Fernet encryption key
         sales_transaction  (dict)  : the dictionary containing all sales transactions
         enc_sales_file     (str)   : name of the binary file used to store the encrypted sales transactions
    Returns: None
    """
    # Create a Fernet object using the encryption key
    fernet = Fernet(key)

    # Convert the sales_transaction dictionary into bytes using pickle
    pickled_sales = pickle.dumps(sales_transaction)

    # Encrypt the pickled bytes
    encrypted_sales = fernet.encrypt(pickled_sales)

    # Open the file in write-binary mode ('wb') - overwrites old content
    with open(enc_sales_file, 'wb') as file:
        # Write the encrypted bytes to the file
        file.write(encrypted_sales)

    # Check that the file actually exists on disk after writing
    if not os.path.exists(enc_sales_file):
        print("Warning: sale file was not saved correctly.")

##############################################################################################################

def decrypt_and_return_stock(key, enc_stock_file):
    """
    Function 12: Reads the encrypted stock file, decrypts its contents, and returns
    the stock (inventory) list. The encrypted bytes are read from the binary file,
    decrypted using the Fernet encryption key, then converted back into a Python
    list using pickle.
    Parameters:
         key            (bytes) : the Fernet encryption key
         enc_stock_file (str)   : name of the binary file storing the encrypted stock
    Returns:
         stock (list) : the decrypted nested list of all items in the inventory
    """
    # Create a Fernet object using the encryption key
    fernet = Fernet(key)

    # Open the file in read-binary mode ('rb') and read the encrypted bytes
    with open(enc_stock_file, 'rb') as file:
        encrypted_stock = file.read()

    # Decrypt the bytes back to the original pickled bytes
    pickled_stock = fernet.decrypt(encrypted_stock)

    # Convert the pickled bytes back into the original Python list
    stock = pickle.loads(pickled_stock)

    # Return the decrypted stock list
    return stock

##############################################################################################################

def decrypt_and_return_sales_transactions(key, enc_sales_file):
    """
    Function 13: Reads the encrypted sales transaction file, decrypts its contents,
    and returns the sales_transaction dictionary. The encrypted bytes are read
    from the binary file, decrypted using the Fernet encryption key, then
    converted back into a Python dictionary using pickle.
    Parameters:
         key            (bytes) : the Fernet encryption key
         enc_sales_file (str)   : name of the binary file storing the encrypted sales transactions
    Returns:
         sales_transaction (dict) : the decrypted dictionary containing all sales transactions
    """
    # Create a Fernet object using the encryption key
    fernet = Fernet(key)

    # Open the file in read-binary mode ('rb') and read the encrypted bytes
    with open(enc_sales_file, 'rb') as file:
        encrypted_sales = file.read()

    # Decrypt the bytes back to the original pickled bytes
    pickled_sales = fernet.decrypt(encrypted_sales)

    # Convert the pickled bytes back into the
    sales_transaction = pickle.loads(pickled_sales)

    # Return the decrypted sales_transaction dictionary
    return sales_transaction

#############################################################################################################


def main():
    """
    Main function: Controls the flow of the application.
    Creates empty stock list and empty sales transactions dictionary.
    Loads or creates the Fernet encryption key from key_file.dat, then loads and
    decrypts saved data from the encrypted binary files, then runs the menu loop
    and calls appropriate functions.
    1. Loads the encryption key from key_file.dat (or generates and saves a new one)
    2. Loads and decrypts stock from encrypted_stock_file.dat (if it exists and has data)
    3. Loads and decrypts sales_transaction from encrypted_sales_file.dat (if it exists and has data)
    4. Displays menu options
    5. Reads user choice
    6. Calls read_item() to read item information
    7. Calls is_unique() to validate serial code
    8. Saves item in stock list and calls encrypt_and_save_stock() to update encrypted_stock_file.dat
    9. Calls display_stock() to display all items
    10. Calls search() to search for an item
    11. Calls sales_transactions() to process sales and update both encrypted binary files
    12. Calls display_sales_transactions() to display sales
    13. Encrypts and saves stock and sales_transaction one final time before ending
    Parameters: None
    Returns: None

    """

    # Create empty stock list and empty sales transaction dictionary
    stock = []
    sales_transaction = {}

    # Name of the file used to store the encryption key
    key_file = "key_file.dat"

    # Name of the binary file used to store the encrypted stock
    enc_stock_file = "encrypted_stock_file.dat"

    # Name of the binary file used to store the encrypted sales transactions
    enc_sales_file = "encrypted_sales_file.dat"

    # Check if the key file exists and has data
    if os.path.exists(key_file) and os.path.getsize(key_file) > 0:
        # Key file exists and has data - read the key
        with open(key_file, 'rb') as file:
            key = file.read()
    else:
        # Key file doesn't exist or is empty - generate a new key and save it
        key = Fernet.generate_key()
        with open(key_file, 'wb') as file:
            file.write(key)

    # Create the encrypted stock file immediately if it doesn't exist yet (empty file)
    if not os.path.exists(enc_stock_file):
        open(enc_stock_file, 'wb').close()

    # Create the encrypted sales file immediately if it doesn't exist yet (empty file)
    if not os.path.exists(enc_sales_file):
        open(enc_sales_file, 'wb').close()

    # Load and decrypt stock data if the encrypted file exists and has data
    if os.path.exists(enc_stock_file) and os.path.getsize(enc_stock_file) > 0:
        stock = decrypt_and_return_stock(key, enc_stock_file)

    # Load and decrypt sales transaction data if the encrypted file exists and has data
    if os.path.exists(enc_sales_file) and os.path.getsize(enc_sales_file) > 0:
        sales_transaction = decrypt_and_return_sales_transactions(key, enc_sales_file)

    # Display author info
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

            # Encrypt and save updated stock after adding the new item
            encrypt_and_save_stock(key, stock, enc_stock_file)
            print(f"The size of inventory/stock encrypted file is:\t{os.path.getsize(enc_stock_file)} bytes")

        # Display all items in stock
        elif choice.upper() == "DISPLAY":
            display_stock(stock, enc_stock_file)

        # Search for an item in stock
        elif choice.upper() == "SEARCH":
            search(stock)

        # Process sales transaction
        elif choice.upper() == "SALES":
            sales_transactions(stock, sales_transaction, key, enc_stock_file, enc_sales_file)

        # Display all sales transactions
        elif choice.upper() == "DISPLAY_SALES":
            display_sales_transactions(sales_transaction, enc_sales_file)

        # End the application
        elif choice.upper() == "END":

            # Encrypt and save current state one final time before ending
            encrypt_and_save_stock(key, stock, enc_stock_file)
            encrypt_and_save_sales_transaction(key, sales_transaction, enc_sales_file)

            print("Thank you - Ending application now .. .. ..")
            break

        # Invalid choice
        else:
            print("Enter valid choice .. ... from the options '[add, display, search, sales, display_sales]'")
            continue



main()