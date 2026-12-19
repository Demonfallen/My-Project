import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import string
import calendar
# =====================================
# reading csv file
path = "C:/Code/IP project - VANSH/item.csv"
df = pd.read_csv(path)
salepath ="C:/Code/IP project - VANSH/sale.csv"
df_sale = pd.read_csv(salepath)
#df_sale['Date'] = pd.to_datetime(df_sale['Date'],dayfirst=True)
paypath = "C:/Code/IP project - VANSH/payment.csv"
df_pay = pd.read_csv(paypath)
userpath = "C:/Code/IP project - VANSH/user.csv"
df_user = pd.read_csv(userpath)
billpath = "C:/Code/IP project - VANSH/bill.csv"
df_bill = pd.read_csv(billpath)
# =====================================
def clear():
    for a in range(5):
        print()
# =====================================        
def wait():
    input("\nPress ENTER KEY to continue...")
    clear()
# =====================================
def add_row():
    global df
    while True:
        try:
            clear()
            # Display current inventory before adding new entry
            print(": Creating Vehicle Record :".center(70, "-"))
            print(df.to_string(index=False))
            print('-' * 70)
            print('\t\t0 - Exit')
            print('\t\t1 - Continue')
            print('-'*70)
            ch = int(input('Enter Your Choice[0-1]: '))
            if ch ==0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            elif ch>1:
                print('\n')
                print('Please Choose[0/1]'.center(70,'.'))
                print('\n')
            else:
                # Get unique CarID with validation
                while True:
                    try:
                        cid = int(input("Item CarID: "))
                        if cid in df['CarID'].values:
                            print("Sorry! CarID is already registered.")
                            print("-" * 50)
                            c= input("Would you like to add additional quantity?[Y/N]: ").upper()
                            while True:
                                try:
                                    if c == 'Y':
                                        s = int(input("Please enter the number of Car to add: "))
                                        if s <= 0:
                                            print('Quantity Cannot be Less then 1')
                                        else:
                                            idx = df[df.CarID == cid].index[0]
                                            df.loc[idx, 'Quantity'] += s  # Update stock
                                            # Save to CSV
                                            df.to_csv(path, index=False)
                                            print("\nRecord added successfully!")
                                            break
                                    else:
                                        print('Back to Main Menue.'.center(70,'-'))
                                        break
                                except ValueError:
                                    print("Oops! Please enter a valid numeric Quanity.")
                            wait()
                        else:
                            # Get brand name (alphabetic only)
                            while True:
                                bdna = input("Brand Name: ").title()
                                if not bdna.isalpha():
                                    print("Sorry! Brand Name should contain only letters.")
                                else:
                                    break
                            # Get model name (non-empty)
                            while True:
                                mdna = input("Model Name: ").title()
                                if mdna.strip() == "":
                                    print("Please enter a valid Model Name.")
                                else:
                                    break
                            # Get purchase price
                            while True:
                                try:
                                    p_rate = float(input("Purchase Price of Car: "))
                                    if p_rate <= 0:
                                        print("Please enter a valid price.")
                                    else:
                                        break
                                except ValueError:
                                    print("Please enter a valid price.")
                            # Get tax percentage
                            while True:
                                try:
                                    tax = float(input("Enter the Tax Percentage: "))
                                    if tax <= 0:
                                        print("Please enter a valid tax percentage.")
                                    else:
                                        break
                                except ValueError:
                                    print("Please enter a valid tax percentage.")
                            # Get commission amount
                            while True:
                                try:
                                    comm = float(input("Enter the  Dealership Commission: "))
                                    if comm <= 0:
                                        print("Please enter a valid Delearship commission.")
                                    else:
                                        break
                                except ValueError:
                                    print("Please enter a valid commission.")
                            # Get quantity
                            while True:
                                try:
                                    qty = int(input("Quantity of Car: "))
                                    if qty <= 0:
                                        print("Please enter a valid quantity.")
                                    else:
                                        break
                                except ValueError:
                                    print("Please enter a valid quantity.")
                            # Calculate selling price
                            s_rate = p_rate + (p_rate * tax / 100) + comm
                            # Show summary before saving
                            print('-' * 70)
                            print(f"\tCarID : {cid}\n\tBrand : {bdna}\n\tModel : {mdna}\n\tP_Price : Rs.{p_rate}\n\tTax : {tax}%\n\tCommission : Rs.{comm}\n\tS_Price : Rs.{s_rate}\n\tQuantity : {qty}")
                            print('-' * 70)
                            # Confirm and save record
                            while True:
                                try:
                                    confirm = input("Do you want to SAVE THIS RECORD (Y/N): ").upper()
                                    if confirm == 'Y':
                                        # Create dictionary and append to DataFrame
                                        dic = {'CarID': cid, 'Brand': bdna, 'Model': mdna,'P_Price': p_rate, 'Tax': tax, 'Commision': comm,'S_Price': s_rate, 'Quantity': qty}
                                        df.loc[len(df)] = dic
                                        # Show updated inventory
                                        print('-' * 70)
                                        print(df.to_string(index=False))
                                        print('-' * 70)
                                        # Save to CSV
                                        df.to_csv(path, index=False)
                                        print("\nRecord added successfully!")
                                        break
                                    elif confirm =='N':
                                        print("\nRecord not saved.")
                                        break
                                    else:
                                        print('Choose[Y/N]')
                                        continue
                                except ValueError:
                                    print('Oops')
                        clear()
                    except ValueError:
                        print("Oops! Please enter a valid numeric CarID.")
                    break
                    wait()
        except ValueError:
            print('Please Choose[0/1]'.center(70,'.'))
# =============================================================
def modify_item():
    while True:
        try:
            global df
            clear()
            # Display inventory for reference
            print(": Editing Car Information :".center(70, "-"))
            print(df.to_string(index=False))
            print('-' * 70)
            print('\t\t0 - Exit')
            print('\t\t1 - Continue')
            print('-'*70)
            ch = int(input('Enter Your Choice[0-1]: '))
            if ch ==0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            elif ch>1:
                print('\n')
                print('Please Choose[0/1]'.center(70,'.'))
                print('\n')
            else:
                while True:
                    try:
                        itmno_input = input("Car ID: ")
                        if not itmno_input.strip() or not itmno_input.isdigit():
                            print("Invalid Car ID.")
                            wait()
                            continue
                        itmno = int(itmno_input)
                        if itmno in df.CarID.values:
                            # Show selected car details
                            print('-' * 70)
                            print(df[df.CarID == itmno].to_string(index=False))
                            print('-' * 70)
                            # Show modification options
                            print('\n1 - Modify a Single Column\n2 - Modify Whole Item\n0 - Exit')
                            x = input('\nEnter your Choice [0-2]: ')
                            if not x.strip():
                                print("Choice cannot be empty.")
                                continue
                                wait()
                            if not x.isdigit():
                                print("Choice must be a number.")
                                continue
                                wait()
                            x = int(x)
                            if x == 0:
                                print('Back to Sub Menu'.center(70,'='))
                                clear()
                                break
    # --------------------------------
    # Modify Whole Item
                            elif x == 2:
                                # Check if CarID exists
                                if itmno not in df['CarID'].values:
                                    print("\nSorry! Car ID does not exist...")
                                    break
                                # Collect new values for the car
                                while True:
                                    bdna = input("Enter New Car Name: ").title()
                                    if not bdna.strip():
                                        print("Car Name cannot be empty.")
                                        wait()
                                    elif not bdna.isalpha():
                                        print("Sorry! Car Name should be only alphabetic.")
                                        wait()
                                    else:
                                        break
                                while True:
                                    mdna = input("Enter New Model Name: ").title()
                                    if not mdna.strip():
                                        print("Please enter Model Name.")
                                        wait()
                                    else:
                                        break
                                while True:
                                    try:
                                        p_rate = float(input("Purchase Price of New Car: "))
                                        if p_rate <= 0:
                                            print("Please enter a valid Purchase Rate.")
                                            wait()
                                        else:
                                            break
                                    except ValueError:
                                        print("Invalid input. Enter a valid number.")
                                while True:
                                    try:
                                        tax = float(input("Enter the Tax Percentage: "))
                                        if tax <= 0:
                                            print("Please enter a valid Tax Percentage.")
                                            wait()
                                        else:
                                            break
                                    except ValueError:
                                        print("Invalid input. Enter a valid number.")
                                while True:
                                    try:
                                        comm = float(input("Enter the Dealership Commission: "))
                                        if comm <= 0:
                                            print("Please enter a valid Commission.")
                                            wait()
                                        else:
                                            break
                                    except ValueError:
                                        print("Invalid input. Enter a valid number.")
                                while True:
                                    try:
                                        qty = int(input("Quantity of Car: "))
                                        if qty <= 0:
                                            print("Please enter a valid Quantity.")
                                            wait()
                                        else:
                                            break
                                    except ValueError:
                                        print("Invalid input. Enter a valid number.")
                                # Recalculate selling price
                                s = p_rate + (p_rate * tax / 100)
                                s_rate = s + s*comm/100
                                #input(s_rate)
                                # Show updated values before saving
                                print(": Newly Updated Values :".center(70, "="))
                                print(f"\tCarID : {itmno}\n\tBrand : {bdna}\n\tModel : {mdna}\n\tP_Price : Rs.{p_rate}\n\tTax : {tax}%\n\tCommission : Rs.{comm}\n\tS_Price : Rs.{s_rate}\n\tQuantity : {qty}")
                                print('-' * 70)
                                # Confirm and save changes
                                while True:
                                    yy = input("Want to SAVE above Data? (Y/N): ").upper()
                                    if not yy.strip():
                                        print("Confirmation cannot be empty.")
                                        continue
                                    if yy == 'Y':
                                        idx = df.loc[df.CarID == itmno].index[0]
                                        df.loc[idx] = {'CarID': itmno, 'Brand': bdna, 'Model': mdna,
                                                        'P_Price': p_rate, 'Tax': tax, 'Commision': comm,
                                                        'S_Price': s_rate, 'Quantity': qty}
                                        df.to_csv(path, index=False)
                                        print("\nData SAVED successfully!")
                                        break
                                    elif yy == 'N':
                                        print("\nMODIFY operation aborted...")
                                        break
                                    else:
                                        print("Only choose [Y/N].")
                                        wait()
    # --------------------------------
    # Modify Single Column
                            elif x == 1:
                                try:
                                    if itmno not in df['CarID'].values:
                                        print("\nSorry! Car ID does not exist...")
                                        break
                                    # Show available columns
                                    print('\nAvailable Columns:')
                                    for i, col in enumerate(df.columns):
                                        print(f"{i}. {col}")
                                    colnum_input = input('\nEnter the column number you want to modify: ')
                                    if not colnum_input.strip() or not colnum_input.isdigit():
                                        print("Invalid column index.")
                                        continue
                                    colnum = int(colnum_input)
                                    if colnum < 0 or colnum >= len(df.columns):
                                        print("Invalid column index.")
                                        continue
                                    colname = df.columns[colnum]
                                    # Restrict modification of CarID and S_Price
                                    if colname == 'CarID':
                                        print("CarID cannot be modified.")
                                    elif colname == 'S_Price':
                                        print("Selling Price cannot be modified directly.")
                                    else:
                                        new_value = input("Enter New Value: ")
                                        if not new_value.strip():
                                            print("Value cannot be empty.")
                                            return    
                                        idx = df.loc[df.CarID == itmno].index[0]
                                        if colname == 'P_Price':
                                            new_value = float(new_value)
                                            df.loc[idx, colname] = new_value
                                            tax = df.loc[idx, 'Tax']
                                            comm = df.loc[idx, 'Commision']
                                            s_rate = new_value + (new_value * tax / 100) + comm
                                            df.loc[idx, 'S_Price'] = s_rate
                                            print("Price updated and S_Price recalculated.")
                                        elif colname == 'Tax':
                                            new_value = float(new_value)
                                            df.loc[idx, colname] = new_value
                                            p_rate = df.loc[idx, 'P_Price']
                                            comm = df.loc[idx, 'Commision']
                                            s_rate = p_rate + (p_rate * new_value / 100) + comm
                                            df.loc[idx, 'S_Price'] = s_rate
                                            print("Tax updated and S_Price recalculated.")
                                        elif colname == 'Commision':
                                            new_value = float(new_value)
                                            df.loc[idx, colname] = new_value
                                            p_rate = df.loc[idx, 'P_Price']
                                            tax = df.loc[idx, 'Tax']
                                            s = p_rate + (p_rate * tax / 100)
                                            s_rate = s + s * new_value/100
                                            df.loc[idx, 'S_Price'] = s_rate
                                            print("Commission updated and S_Price recalculated.")
                                        elif colname == 'Quantity':
                                            new_value = int(new_value)
                                            df.loc[idx, colname] = new_value
                                        elif colname == 'Brand':
                                            if not new_value.isalpha():
                                                print("Invalid brand name. Only letters are allowed. Modification aborted.")
                                                return
                                            df.loc[idx, colname] = new_value.title()
                                        else:
                                            df.loc[idx, colname] = new_value
                                        df.to_csv(path, index=False)
                                        print("\nData SAVED successfully!")
                                except ValueError:
                                    print("Invalid input. Modification aborted.")
                        else:
                            print('Soory Car ID not Found')
                            wait()
                    except ValueError:
                        print('Please Choose only [1/2]')
                        wait()
                    break
                    clear()
        except ValueError:
            print('Oops')
            wait()
            clear()
# ======================================================================            
def remove_row():
    # Allows user to remove a car record from the inventory
    global df
    while True:
        try:
            clear()
            print(": Removing  Car Record :".center(70, "-"))
            # Display current inventory
            print(df.to_string(index=False))
            print('-' * 70)
            print('\t\t0 - Exit')
            print('\t\t1 - Continue')
            print('-'*70)
            ch = int(input('Enter Your Choice[0-1]: '))
            if ch ==0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            elif ch>1:
                print('\n')
                print('Please Choose[0/1]'.center(70,'.'))
                print('\n')
            else:
                while True:
                    try:
                        # Ask user for CarID to remove
                        itno = int(input("Enter CarID to be removed[0-Exit]: "))
                        if itno ==0:
                            print("Back to Sub Menue".center(70,'-'))
                            break
                        # Check if CarID exists in the DataFrame
                        if itno in list(df.CarID):
                            # Get index of the matching CarID
                            idx = df.loc[df.CarID == itno].index[0]
                            # Show the selected record before deletion
                            print('-' * 70)
                            print(df.loc[df.CarID == itno].to_string(index=False))
                            print('-' * 70)
                            # Confirm deletion
                            yy = input("\t\tDo you want to REMOVE this record? (Y/N): ").upper()
                            print('-'*70)
                            if yy == 'Y':
                                # Remove the record from DataFrame
                                df = df.drop(idx, axis=0)
                                # Save updated DataFrame to CSV
                                df.to_csv(path, index=False)
                                # Show confirmation and updated inventory
                                print("\nRecord has been removed successfully.")
                                break
                            elif yy == 'N':
                                # User chose not to delete
                                print("Operation aborted.")
                                break
                            else:
                                # Invalid confirmation input
                                print("Please choose [Y/N].")
                        else:
                            # CarID not found in inventory
                            print("Sorry, record not found.")
                            print('-' * 70)
                            wait()
                    except ValueError:
                        print('Oops')
        except ValueError:
            print('PLease Write Valid Answer')
            print("\n")
# ======================================================================
def sale_item():  # Handles car sale transaction
    while True:
        try:
            clear()
            print(" : Logging Sale Car : ".center(70, "-"))
            print(df.to_string(index=False))  # Show available cars
            print('-' * 70)
            print('\t\t0 - Exit')
            print("\t\t1- Continue")
            print('-'*70)
            ch = int(input('Enter Your Choice[0-1]: '))
            if ch== 0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            elif ch >1 :
                print('Soory Invalid choice')
                print('Choose[0-1]')
            else:
                # Get customer name with validation
                while True:
                    try:
                        customer_name = input('Enter Customer Name: ').title()
                        if not customer_name.strip():
                            print("Name cannot be empty.")
                            wait()
                        elif not customer_name.replace(" ", ""):
                            print("Name must contain only letters.")
                            wait()
                        else:
                            break
                    except ValueError:
                        print("Oops!")
                # Choose ID type for verification
                while True:
                    try:
                        print('Submit any one of the following:\n\t\t1 - Aadhaar Card\n\t\t2 - PAN Card\n\t\t3 - Voter ID')
                        id_options = {1: "Aadhaar Card", 2: "PAN Card", 3: "Voter ID"}
                        id_choice = int(input("Enter your Verification ID: "))
                        if id_choice in id_options:
                            customer_id = id_options[id_choice]
                            break
                        else:
                            print("Please choose a number between 1 and 3.")
                            wait()
                    except ValueError:
                        print("Please choose a number between 1 and 3.")
                # Select car by CarID with validation
                while True:
                    car_id_input = input("Enter CarID: ")
                    if not car_id_input.strip():
                        print("CarID cannot be empty.")
                        wait()
                        continue
                    if not car_id_input.isdigit():
                        print("CarID must be a number.")
                        wait()
                        continue
                    car_id = int(car_id_input)
                    if car_id not in list(df['CarID']):
                        print("CarID not found.")
                        wait()
                        continue
                    else:
                        break
                # Begin sale transaction
                idx = df[df.CarID == car_id].index[0] # capturing index number
                print('-' * 70)
                print(df.loc[idx:idx].to_string(index=False))  # Show selected car details
                print('-' * 70)
                available_qty = df.loc[idx, 'Quantity']
                # if pqty is 0
                if df.loc[idx, 'Quantity'] == 0:
                    print('Soory Quantity is 0')
                else:
                    # Get selling quantity with validation
                    while True:
                        selling_qty_input = input("Enter Selling Quantity: ")
                        if not selling_qty_input.strip():
                            print("Selling Quantity cannot be empty.")
                            wait()
                            continue
                        if selling_qty_input.isalpha():
                            print("Selling Quantity must be a number.")
                            wait()
                            continue
                        selling_qty = int(selling_qty_input)
                        if selling_qty > available_qty:
                            print("Sorry! Selling quantity cannot be more than current stock.")
                            wait()
                        elif selling_qty <= 0:
                            print("Selling Quantity must be greater than zero.")
                            wait()
                        else:
                            break
                    # Prepare transaction details
                    date = datetime.today().date().strftime("%d-%m-%Y")
                    time = datetime.now().strftime('%H:%M:%S %p')
                    brand_name = df.loc[idx, 'Brand']
                    model_name = df.loc[idx, 'Model']
                    selling_price = df.loc[idx, 'S_Price']
                    df.loc[idx, 'Quantity'] -= selling_qty  # Update stock
                    total_amount = selling_price * selling_qty
                    profit_amount = (selling_price - df.loc[idx, 'P_Price']) * selling_qty
                    # Choose car color
                    print('Choose Car Color from the following')
                    print("\t1 - Red\n\t2 - Black\n\t3 - Green\n\t4 - Yellow\n\t5 - Orange\n\t6 - Blue")
                    print('-' * 70)
                    color_options = {1: "Red", 2: "Black", 3: "Green", 4: "Yellow", 5: "Orange", 6: "Blue"}
                    while True:
                        color_choice_input = input("Select a color by number (1-6): ")
                        if not color_choice_input.strip():
                            print("Color choice cannot be empty.")
                            wait()
                            continue
                        if not color_choice_input.isdigit():
                            print("Color choice must be a number.")
                            wait()
                            continue
                        color_choice = int(color_choice_input)
                        if color_choice in color_options:
                            car_color = color_options[color_choice]
                            break
                        else:
                            print("Please choose a number between 1 and 6.")
                    # Choose payment method
                    print("\t1 - Cash\n\t2 - Online\n\t3 - Cheque\n\t4 - EMI (Every Monthly Installment)")
                    payment_options = {1: "Cash", 2: "Online", 3: "Cheque", 4: "EMI"}
                    while True:
                        payment_choice_input = input("Select a Payment Method by number (1-4): ")
                        if not payment_choice_input.strip():
                            print("Payment method cannot be empty.")
                            wait()
                            continue
                        if not payment_choice_input.isdigit():
                            print("Payment method must be a number.")
                            continue
                            wait()                            
                        payment_choice = int(payment_choice_input)
                        if payment_choice in payment_options:
                            payment_method = payment_options[payment_choice]
                            break
                        else:
                            print("Please choose a number between 1 and 4.")
                    # Enter down payment amount
                    while True:
                        print('-'*70)
                        print('Total Amount:',total_amount)
                        print('-'*70)
                        down_payment_input = input("Enter the Down Payment Amount: ")
                        if not down_payment_input.strip():
                            print("Down Payment cannot be empty.")
                            wait()
                            continue
                        try:
                            down_payment = float(down_payment_input)
                            if down_payment > total_amount:
                                print("Down Payment cannot be more than total amount.")
                                wait()
                            elif down_payment <= 0:
                                print("Down Payment must be greater than zero.")
                                wait()
                            else:
                                break
                        except ValueError:
                            print("Down Payment must be a valid number.")
                    # checking if payment status is clear or not
                    balance_due = total_amount - down_payment
                    if balance_due == 0:
                        x = 'Cleared'
                    else:
                        x = 'Not Cleared'
                    # Show transaction summary
                    print('-' * 70)
                    print("\tName:", customer_name, "\n\tID:", customer_id, "\n\tCarID:", car_id, "\n\tBrand:", brand_name,
                          "\n\tModel:", model_name, "\n\tColor:", car_color, "\n\tT_Amount: Rs.",total_amount,
                          '\n\tS_Quantity:', selling_qty, '\n\tPayment:', payment_method, '\n\tD_Amount: Rs.',down_payment)
                    print('-' * 70)
                    # Confirm and save transaction
                    while True:
                        confirm = input("Want to save this transaction? (Y/N): ").upper()
                        if not confirm.strip():
                            print("Confirmation cannot be empty.")
                            continue
                        if confirm == 'Y':
                            # Generate unique invoice number
                            invoice = int(datetime.now().strftime("%H%M%S"))
                            while invoice in df_sale['Invoice'].values:
                                invoice += 1  # Ensure uniqueness
                            # status of customer payment cleared or not
                            # Prepare records for sale and payment
                            sale_record = {
                                'Date': date, 'Time': time, 'Invoice': invoice, 'Name': customer_name, 'ID': customer_id,
                                'CarID': car_id, 'Brand': brand_name, 'Model': model_name, 'Color': car_color,
                                'S_Price': selling_price, 'S_Quantity': selling_qty, 'T_Amount': total_amount,
                                'P_Method': payment_method, 'Profit': profit_amount}
                            payment_record = {
                                'Invoice': invoice, 'Name': customer_name, 'CarID': car_id, 'T_Amount': total_amount,
                                'P_Method': payment_method, 'D_Amount': down_payment, 'B_Amount': balance_due,'Status':x}
                            bill_record = {
                                'Date': date, 'Time': time, 'Invoice': invoice, 'Name': customer_name, 'ID': customer_id,
                                'CarID': car_id, 'Brand': brand_name, 'Model': model_name, 'Color': car_color,
                                'S_Price': selling_price, 'S_Quantity': selling_qty, 'T_Amount': total_amount,
                                'P_Method': payment_method, 'Profit': profit_amount, 
                                'D_Amount': down_payment, 'B_Amount': balance_due}
                            if selling_qty <6: # telling if qty less then 6 
                                print("Alert: Inventory is low. Please proceed with ordering more cars.")
                            # Save records to respective DataFrames and CSVs
                            df.loc[idx, 'Quantity'] -= selling_qty  # Update stock
                            df_sale.loc[len(df_sale)] = sale_record
                            df_sale.to_csv(salepath, index=False)
                            df_pay.loc[len(df_pay)] = payment_record
                            df_pay.to_csv(paypath, index=False)
                            df_bill.loc[len(df_bill)] = bill_record
                            df_bill.to_csv(billpath, index=False)
                            print("Sale transaction completed.")
                            # Generate and display bill
                            print('-' * 100)
                            print()
                            print("\t\t", "SHREEJI AUTOMOTORS".center(70, "-"))
                            print("\t\t", "Plot No. 47, Velocity Industrial Estate")
                            print("\t\t", "Sector 9B, Ring Road Extension")
                            print("\t\t", "Surat Metro Zone, Gujarat – 395008")
                            print("\t\t", "Phone: +91 9876543210")
                            print("\t\t", "Email: contact@sgrrejiauto.in")
                            print("\t\t", "-" * 70)
                            print("\t\t", f"{'Invoice No.:':<15}{invoice:<20}Date: {date}")
                            print("\t\t", f"{'Customer:':<15}{customer_name:<20}Time: {time}")
                            print("\t\t", "-" * 70)
                            print("\t\t", f"{'Brand':<12}{'Model':<15}{'Color':<10}{'Qty':<4}{'Amount':>12}")
                            print("\t\t", f"{brand_name:<12}{model_name:<15}{car_color:<10}{selling_qty:<4}{'Rs.' + format(selling_price, ','):>14}")
                            print("\t\t", f"{'Total Amount:':<40}Rs. {total_amount:,}")
                            print("\t\t", "-" * 70)
                            print("\t\t", f"{'Payment Method:':<40}{payment_method}")
                            print("\t\t", f"{'Down Payment:':<40}Rs. {down_payment:,}")
                            print("\t\t", f"{'Balance Due:':<40}Rs. {balance_due:,}")
                            print("\t\t", "-" * 70)
                            print("\t\t", "Thank You".center(70, "-"))
                            print()
                            print('-' * 100)
                            wait()
                            break
                        elif confirm == 'N':
                            # User chose not to save the transaction
                            print("Transaction aborted.")
                            break
                        else:
                            # Invalid confirmation input
                            print("Please choose [Y/N].")
                        wait()
        except ValueError:
            print('Error')
# =====================================
def tan():
    while True:
        try:
            clear()
            # Convert 'Date' column to datetime format for filtering
            df_sale['Date'] = pd.to_datetime(df_sale['Date'], dayfirst=True)
            # Display full sales record
            print('-' * 70)
            print(df_sale[['CarID','Name','Invoice','Date','Time']].to_string(index=False))
            print('-' * 70)
            # Show report menu
            print(" : Car Sale History : ".center(70, "-"))
            print('\t1. \tYearly Report')
            print('\t2. \tMonthly Report')
            print('\t3. \tDaily Report')
            print("\t0. \tExit")
            ch = int(input('Enter your choice [0-3]: '))
     # ----------------------------------------
     # Yearly Report
            if ch == 1:
                while True:
                    y = int(input("Enter Year: "))
                    if y <= 0:
                        print('Sorry! No such year exists.')
                    else:
                        # Filter records by year
                        result = df_sale[df_sale['Date'].dt.year == y]
                        if not result.empty:
                            print("OK: Records found.")
                            print(result.to_string(index=False))
                        else:
                            print("Sorry! No record found.")
                        break
    # ----------------------------------------
    # Monthly Report 
            elif ch == 2:
                while True:
                    y = int(input("Enter Year: "))
                    if y <= 0:
                        print('Sorry! Such a year cannot exist.')
                        wait()
                    else:
                        break
                while True:
                    m = int(input("Enter Month: "))
                    if m > 12 or m <= 0:
                        print('Sorry! Such a month cannot exist.')
                        wait()
                    else:
                        break
                # Filter records by year and month
                result = df_sale[(df_sale['Date'].dt.year == y) & (df_sale['Date'].dt.month == m)]
                if not result.empty:
                    print("OK: Records found.")
                    print(result.to_string(index=False))
                else:
                    print("Sorry! No record found.")
    # ----------------------------------------
    # Daily Report
            elif ch == 3:
                while True:
                    y = int(input("Enter Year: "))
                    if y <= 0:
                        print('Sorry! Such a year cannot exist.')
                        wait()
                    else:
                        break
                while True:
                    m = int(input("Enter Month: "))
                    if m > 12 or m <= 0:
                        print('Sorry! Such a month cannot exist.')
                        wait()
                    else:
                        break
                while True:
                    d = int(input("Enter Day: "))
                    if d <= 0 or d > 31:
                        print('Sorry! Such a day cannot exist.')
                        wait()
                    else:
                        break
                # Filter records by exact date
                dt = pd.to_datetime(f"{y}-{m}-{d}")
                result = df_sale[df_sale['Date'] == dt]
                if not result.empty:
                    print("OK: Records found.")
                    print(result.to_string(index=False))
                else:
                    print("Sorry! No record found.")
    # ----------------------------------------
    # Exit Option
            elif ch == 0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            wait()
        except ValueError:
            print("Enter Valid Choice")
# =====================================
def pay():
    global df_pay
    while True:
        try:
            clear()
            print(" : Updating Customer Payment Record  : ".center(70, "-"))
            print(df_pay[['CarID','Name','Invoice','B_Amount','Status']].to_string(index=False))  # Display all customer payment records
            print('-'*70)
            print('\t\t0 - Exit')
            print("\t\t1- Continue")      
            print('-' * 70)
            ch = int(input('Enter Your Choice[0-1]'))
            if ch== 0:
                print('\n')
                print('Back to Main Menu'.center(70,'='))
                print('\n')
                break
            elif ch >1 :
                print('Soory Invalid choice')
                print('Choose[0-1]')
            else:
                while True:
                    try:
                        inv = int(input("Enter Invoice Number: "))  # Prompt user to enter invoice number
                        # Convert invoice column to list for quick lookup
                        L = list(df_pay['Invoice'])
                        if inv in L:  # Check if invoice exists
                            idx = df_pay[df_pay.Invoice == inv].index[0]  # Get row index for the invoice
                            # Show selected invoice details to the user
                            print('-' * 70)
                            print(df_pay.loc[idx:idx].to_string(index=False))
                            print('-' * 70)
                            amt = float(input('Enter the Amount to be Paid: '))  # Ask for payment amount
                            if amt > df_pay.loc[idx, 'B_Amount']:
                                # Overpayment: calculate refund and mark account as cleared
                                r_amt = amt - df_pay.loc[idx, 'B_Amount']
                                print(f"Rs. {r_amt:.2f} will be returned to {df_pay.loc[idx, 'Name']} within 15 working days.")
                                df_pay.loc[idx, 'Status'] = 'Cleared'
                                df_pay.to_csv(paypath, index=False)
                            elif amt <= 0:
                                # Invalid payment amount entered
                                print('Sorry! Amount is invalid.')
                                wait()
                            else:
                                # Valid payment: reduce balance and update status if cleared
                                df_pay.loc[idx, 'B_Amount'] -= amt
                                updated_balance = df_pay.loc[idx, 'B_Amount']
                                if updated_balance == 0:
                                    # Full payment received: mark account as cleared
                                    df_pay.loc[idx, 'Status'] = 'Cleared'
                                else:
                                    # Partial payment: show updated invoice details
                                    print("-" * 70)
                                    print(df_pay.loc[idx:idx].to_string(index=False))
                                    print("-" * 70)
                                df_pay.to_csv(paypath, index=False)
                                # Notify user of payment status
                                if updated_balance > 0:
                                    print('Balance amount reduced.')
                                else:
                                    print('Balance amount cleared.')
                        else:
                            # Invoice number not found in records
                            print('Sorry! No invoice number found.')
                        break
                        wait()
                    except ValueError:
                        # Handles non-numeric input gracefully
                        print('Oops! Invalid input. Please enter a numeric value.')
        except ValueError:
            print('Oops')
#==============================================
def pas_change():
    # change password
    print(": Changing Password :".center(70, "-"))
    print('_'*70)
    while True:
        try:
            pas = input('Enter Old Password: ')
            if len(pas) == 0:
                print("Sorry, password cannot be empty")
                continue
            else:
                while True:
                    if pas in df_user['password'].values:  # checking password stored or not
                        new_pas = input('Enter New Password: ')
                        if len(new_pas) > 8:
                            print('Password cannot be more than 8 characters')
                            wait()
                        elif len(new_pas) == 0:
                            print("Sorry, password cannot be empty")
                            wait()
                        elif new_pas.isalpha():  # cannot be alphabetic only
                            print(f"Password '{new_pas}' is invalid: must include numbers and not be purely alphabetic.")
                            wait()
                        elif new_pas.isdigit():  # cannot be numeric only
                            print(f"Password '{new_pas}' is invalid: must include alphabetic characters and not be purely numeric.")
                            wait()
                        elif new_pas in df_user['password'].values:  # confirming if new pass is same as old
                            print('New password is same as old password')
                            wait()
                        else:
                            print(f"Do you want to save new password '{new_pas}'?")
                            yy = input("[Y/N]: ").upper()  # confirming to change or not
                            if yy == 'Y':
                                df_user['password'] = new_pas
                                df_user.to_csv(userpath, index=False)
                                print('Password changed')
                                break
                            elif yy == 'N':
                                print('OK')
                                wait()
                                continue
                    else:
                        print('Sorry, password is wrong')
                        break
            break
            wait()
        except ValueError:
            print('Oops')
#--------------------------------------------------------------------
def bill():
    print(": Generate Car Invoice: ".center(70, "-"))
    print(df_sale[['Date','Invoice','Name']].to_string(index=False))
    print('_'*70)
    while True:
        try:
            inv = int(input('Enter Invoice Number: '))
            # Check if the invoice exists
            if inv in df_bill['Invoice'].values:
                # Get the index of the matching invoice
                idx = df_sale.loc[df_sale.Invoice == inv].index[0]
                # Extract relevant data
                qty = df_bill.loc[idx, 'S_Quantity']
                date = df_bill.loc[idx, 'Date']
                time = df_bill.loc[idx, 'Time']
                brand_name = df_bill.loc[idx, 'Model']
                model_name = df_bill.loc[idx, 'Brand']
                color = df_bill.loc[idx, 'Color']
                cust = df_bill.loc[idx, 'Name']
                s_price = df_bill.loc[idx, 'S_Price']
                t_amt = df_bill.loc[idx, 'T_Amount']
                p_method = df_bill.loc[idx, 'P_Method']
                d_pay = df_bill.loc[idx, 'D_Amount']
                b_due = df_bill.loc[idx, 'B_Amount']
                # Display formatted bill
                print('-' * 100)
                print()
                print("\t\t", "SHREEJI AUTOMOTORS".center(70, "-"))
                print("\t\t", "Plot No. 47, Velocity Industrial Estate")
                print("\t\t", "Sector 9B, Ring Road Extension")
                print("\t\t", "Surat Metro Zone, Gujarat – 395008")
                print("\t\t", "Phone: +91 9876543210")
                print("\t\t", "Email: contact@sgrrejiauto.in")
                print("\t\t", "-" * 70)
                print("\t\t", f"{'Invoice No.:':<15}{inv:<20}Date: {date}")
                print("\t\t", f"{'Customer:':<15}{cust:<20}Time: {time}")
                print("\t\t", "-" * 70)
                print("\t\t", f"{'Brand':<12}{'Model':<15}{'Color':<10}{'Qty':<4}{'Amount':>12}")
                print("\t\t", f"{brand_name:<12}{model_name:<15}{color:<10}{qty:<4}{'Rs.' + format(s_price, ','):>14}")
                print("\t\t", "-" * 70)
                print("\t\t", f"{'Total Amount:':<40}Rs. {t_amt:,}")
                print("\t\t", "-" * 70)
                print("\t\t", f"{'Payment Method:':<40}{p_method}")
                print("\t\t", f"{'Down Payment:':<40}Rs. {d_pay:,}")
                print("\t\t", f"{'Balance Due:':<40}Rs. {b_due:,}")
                print("\t\t", "-" * 70)
                print("\t\t", "Thank You".center(70, "-"))
                print()
                print('-' * 100)
                break
            else:
                print('Sorry Invoice Number Not Found')
                break
            wait()
        except ValueError as e:
            print('Invalid input. Please enter a numeric Invoice Number.')
# --------------- GRAPH----------------
# =====================================
def sold_graph():
    # Plot a horizontal bar chart showing car brands vs selling prices
    df.plot('Brand', 'S_Price', kind="barh", color = ['r', 'g', 'b', 'c', 'm', 'y', 'k'])
    # Set chart titles and axis labels
    plt.title('Car and Selling Price',fontname='serif', fontsize = 15, color = 'm')  
    plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
    plt.ylabel('Car Name')
    plt.xlabel('Selling Price')
    plt.xticks(rotation=0)
    # Add value labels to each bar for clarity
    for index, value in enumerate(df['S_Price']):
        plt.text(value, index, f'Rs. {value:,}', va='center', fontsize=9)
    # Display the chart
    plt.show()
# =====================================
def price_graph():
    # Line chart showing car brands vs purchase prices
    df.plot('Brand', 'P_Price', kind='line', c = 'blue', ls = '--',marker = 'o',ms =8,mfc = 'red',mec = 'black',lw = 2,)
    plt.title('Car and Purchase Rate',fontname='serif', fontsize = 15, color = 'm')
    plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
    plt.xlabel('Car Name')
    plt.ylabel('Purchase Price')
    plt.xticks(rotation=0)
    #plt.legend()
    # Add price labels at each data point
    for index, value in enumerate(df['P_Price']):
        plt.text(index, value, f'Rs. {value:,}', ha='center', va='bottom', fontsize=9)
    plt.show()
# =====================================
def sale_graph():
    # Convert 'Date' column to datetime format
    df_sale['Date'] = pd.to_datetime(df_sale['Date'], dayfirst=True)
    while True:
        # Display full sales data
        print('-' * 70)
        print(df_sale[['CarID','Name','Invoice','Date','Time']].to_string(index=False))
        print('-' * 70)
        # Menu options
        print(" : Car Sale Distribution Report: ".center(70, "-"))
        print('\t1. \tTotal Car Sales')
        print('\t2. \tYear-wise Car Sales')
        print('\t3. \tMonth-wise Car Sales')
        print('\t0. \tExit')
        print('-'*70)
        ch = int(input('Enter Your Choice [0-3]: '))
#-------------------------------------------------------------------------------
        # Option 1: Year-wise total car sales (no input needed)
        if ch == 1:
            grp = df_sale.groupby(df_sale['Brand'])['S_Quantity'].sum()
            # Pie chart
            plt.pie(grp, labels=grp.index, autopct='%1.1f%%', startangle=90)
            plt.title("Sale Distribution",fontname='serif', fontsize = 15, color = 'm')
            plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
            plt.axis('equal')
            plt.show()
#--------------------------------------------------------------------
        # Option 2: sales for a specific year
        elif ch == 2:
            # Ask for Year
            while True:
                y = int(input("Enter Year  : "))
                if y < 0:
                    print('No Such Year is There')
                    wait()
                else:
                    break
            # Filter records by year
            result_df = df_sale[df_sale['Date'].dt.year == y]
            if len(result_df) != 0:
                # Group by month and sum quantities
                grp = result_df.groupby(result_df['Brand'])['S_Quantity'].sum()
                # Pie chart
                plt.pie(grp, labels=grp.index, autopct='%1.1f%%', startangle=90)
                plt.title(f"Sale Distribution for {y}",fontname='serif', fontsize = 15, color = 'm')
                plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
                plt.axis('equal')
                plt.show()
            else:
                print("Sorry! No record found!")
#-----------------------------------------------------------------
        # Option 3: sales for a specific year and month
        elif ch == 3:
            # Ask for Year
            while True:
                y = int(input("Enter Year  : "))
                if y < 0:
                    print('No Such Year is There')
                    wait()
                else:
                    break
            # Ask for Month
            while True:
                m = int(input("Enter Month : "))
                if m > 12 or m <= 0:
                    print('No Such Month Can be There')
                    wait()
                else:
                    break
            # Filter records by year and month
            result_df = df_sale[(df_sale['Date'].dt.year == y) & (df_sale['Date'].dt.month == m)]
            if len(result_df) != 0:
                # Group by brand and sum quantities
                grp = result_df.groupby('Brand')['S_Quantity'].sum()
                # Print summary
                # Pie chart
                plt.pie(grp, labels=grp.index, autopct='%1.1f%%', startangle=90)
                plt.title(f"Sale Distribution for {y}-{m}",fontname='serif', fontsize = 15, color = 'm')
                plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
                plt.axis('equal')
                plt.show()
            else:
                print("Sorry! No record found!")
#-----------------------------------------------------------------
        # Option 0: Exit
        elif ch == 0:
            print('\n')
            print('Back to Sub Menu'.center(70,'='))
            print('\n')
            break
        # Invalid choice
        else:
            print('Sorry, Invalid Choice')
        wait()
# =====================================
def profit_graph():
    # Convert 'Date' column to datetime format
    df_sale['Date'] = pd.to_datetime(df_sale['Date'], dayfirst=True)
    while True:
        # Display full sales data
        print('-' * 70)
        print(df_sale[['CarID','Name','Invoice','Date','Time','Profit']].to_string(index=False))
        print('-' * 70)
        # Menu options
        print('\t1. \tTotal Sales Profit')
        print('\t2. \tYear-wise Sales Profit')
        print('\t3. \tMonth-wise Sales Profit')
        print('\t0. \tExit')
        ch = int(input('Enter Your Choice [0-3]: '))
        # Option 1: Year-wise profit summary (no input needed)
#------------------------------------------------------------------
        if ch == 1:
            grp = df_sale.groupby(df_sale['Date'].dt.year)['Profit'].sum()
            grp.plot(kind='bar',color = ['r', 'g', 'b', 'c', 'm', 'y', 'k'])
            for i, (year, profit) in enumerate(grp.items()):
                plt.text(i, profit, f'Rs. {profit}', ha='center', va='bottom')
            plt.title("Year-wise Profit Report",fontname='serif', fontsize = 15, color = 'm')
            plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
            plt.xlabel("Year")
            plt.ylabel("Profit")
            plt.xticks(rotation=0)
            plt.show()
#----------------------------------------------------------------------
# Option 2: Month-wise profit summary for a specific year
        elif ch == 2:
            while True:
                y = int(input("Enter Year  : "))
                if y <= 0:
                    print("Sorry, no such year exists")
                    wait()
                else:
                    break
            result_df = df_sale[df_sale['Date'].dt.year == y]
            if len(result_df) != 0:
                grp = result_df.groupby(result_df['Date'].dt.month)['Profit'].sum()
                grp.plot(kind='bar',color = ['r', 'g', 'b', 'c', 'm', 'y', 'k'])
                for i, (month, profit) in enumerate(grp.items()):
                    plt.text(i, profit, f'Rs. {profit}', ha='center', va='bottom')
                plt.title(f"Profit Report for {y}",fontname='serif', fontsize = 15, color = 'm')
                plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
                plt.xlabel("Month")
                plt.ylabel("Profit")
                month_names = [calendar.month_abbr[m] for m in grp.index]
                plt.xticks(ticks=range(len(month_names)), labels=month_names)
                plt.show()
            else:
                print("Sorry! No record found!")
#----------------------------------------------------------------
# Option 3: Brand-wise profit for a specific year and month
        elif ch == 3:
            # Ask for Year
            while True:
                y = int(input("Enter Year  : "))
                if y <= 0:
                    print("Sorry, no such year exists")
                    wait()
                else:
                    break
            # Ask for Month
            while True:
                m = int(input("Enter Month : "))
                if m <= 0 or m > 12:
                    print("Sorry, no such month exists")
                    wait()
                else:
                    break
            # Filter records by year and month
            result_df = df_sale[(df_sale['Date'].dt.year == y) & (df_sale['Date'].dt.month == m)]
            if len(result_df) != 0:
                # Group by day number and sum profits
                grp = result_df.groupby(result_df['Date'].dt.day)['Profit'].sum()
                # Print summary
                # Bar chart
                grp.plot(kind='bar',color = ['r', 'g', 'b', 'c', 'm', 'y', 'k'])
                for i, (day, profit) in enumerate(grp.items()):
                    plt.text(i, profit, f'Rs. {profit}', ha='center', va='bottom')
                plt.title(f"Profit Report for {y}-{m:02d}",fontname='serif', fontsize = 15, color = 'm')
                plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
                plt.xlabel("Day of Month")
                plt.ylabel("Profit")
                day_labels = [f"{d:02d}" for d in grp.index]
                plt.xticks(ticks=range(len(day_labels)), labels=day_labels, rotation=45)
                plt.show()
            else:
                print("Sorry! No record found!")
#-------------------------------------------------------------------
# Option 0: Exit
        elif ch == 0:
            print('\n')
            print('Back to Sub Menu'.center(70,'='))
            print('\n')
            break
        else:
            print('Sorry, Invalid Choice')
        wait()
#========================================================
def pay_graph():
    # Display full payment DataFrame
    #print('-' * 70)
    #print(df_pay.to_string(index=False))
    #print('-' * 70)
    # Title block
    # Count payment statuses (e.g., Paid, Unpaid)
    count = df_pay['Status'].value_counts()
    # Plot pie chart
    plt.pie(count, labels=count.index, autopct='%1.1f%%', startangle=90,wedgeprops = {'width': 0.5})
    plt.title("Payment Status",fontname='serif', fontsize = 15, color = 'm')
    plt.suptitle('Shreeji Automotors', fontname='Comic Sans MS', fontsize = 18, color = 'g')
    plt.axis('equal')
    plt.show()
    wait()
# =====================================
#=============== Python code - MENU ==============
def menu():
    while True:
        try:
            clear()
            now = datetime.now()
            print(now.strftime("%d/%m/%Y \t\t\t\t\t\t %H:%M:%S %p"))
            print(": SHREEJI AUTOMOTERS :".center(70, '='))
            print("\t1. Create Vehicle Record")
            print("\t2. Edit Car Information")
            print("\t3. Remove Car Information")
            print("\t4. View Car Inventory")
            print("\t5. Generate Sale Car Record")
            print("\t6. Car Sale History")
            print("\t7. Update Customer Payment Record")
            print("\t8. Check Customer Payment Record")
            print("\t9. Data Analysis")
            print("\t10. Generate Car Invoice")
            print("\t11. Password Change")
            print("\t0. Exit")
            print('='*70)
            ch = int(input("Enter your choice [0-11]:"))
            if ch == 1: # add Car Detailes
                add_row()
            elif ch == 2: # Modify Car
                modify_item()
            elif ch == 3: #Remove Car Deatailes
                remove_row()
            elif ch == 4: # Display car detailes
                print(" : Car Inventory : ".center(70,"-"))
                print(df.to_string(index = False))
                print('-'*70)
            elif ch == 5:
                sale_item()
            elif ch==6:
                tan()
            elif ch==7:
                pay()
            elif ch==8:
                print(" : Customer Payment Record : ".center(70,"-"))
                print(df_pay.to_string(index = False))
                print('-'*70)
            elif ch ==10:
                bill()
            elif ch==11:
                pas_change()
            elif ch == 9:
                # Sub Menu for Charts.... (STARTS)
                while True:
                    try:
                        print()
                        print("Data Analysis Menu:".center(70,'-'))
                        print("\t 1. \tCar Selling Price")
                        print("\t 2. \tCar Purchase Price")
                        print("\t 3. \tCar Sale Distribution Report")
                        print("\t 4. \tCar Sales Profit Analysis")
                        print("\t 5. \tPayment Status Report")
                        print("\t 0. \tExit to Main Menu")
                        ch = int(input("Enter your Choice [0-5]:"))
                        if ch == 0:
                            print('\n')
                            print("Back to Main Menu...".center(70,'-'))
                            break
                        elif ch == 1:
                            # Chart for 1. Car Sold
                            #ItemNo,ItemName,P_rate,P_qty
                            sold_graph()
                        elif ch == 2:
                            # Chart for 2. Car Price
                            price_graph()
                        elif ch==3:
                            # Chart 3 for monthly, car sale
                            sale_graph()
                        elif ch==4:
                            # Chart 4 for monthly sal profit
                            profit_graph()
                        elif ch ==5:
                            pay_graph()
                    except ValueError as e:
                        print('PLease Enter Valid Choice')
                        #print(e)
                        wait()
            elif ch == 0:
                #print("Thank you!")
                #print('Visit Again')
                return ch
                #break
            else:
                print("\n\tInvalid Choice!...")
            wait()
        except ValueError as e:
            print('PLease Enter Valid Choice')
            print(e)
            wait()
#================================================            
# login user
while True:
    try:
        # Ask for username
        user = input('Enter User Name: ').title()
        if user.strip() == "":
            print("Oops! Username cannot be empty.")
            continue  # Retry
        # Ask for password
        pas = input('Enter Password: ').strip()
        if pas == "":
            print("Oops! Password cannot be empty.")
            continue  # Retry
        # Check if username-password pair exists
        if ((df_user['user'] == user) & (df_user['password'] == pas)).any():
            print("Login successful!\n")
            s = 'WELCOME ' + user
            print(s.center(70, '='))
            print()  # Pause before menu
            ret_val = menu()  # Activate main menu
            if ret_val == 0:
                print("\n\t\t\tThanks...")
                print("\t\tHave a nice day ahead!")
                print()
                print('Logging Out'.center(70,'='))
                break  # Exit loop
        else:
            print("Sorry, Username or Password is Incorrect.")
            wait()
            break  # inccorect 
    except ValueError:
        print("Please enter valid input.")
        wait()
        continue
