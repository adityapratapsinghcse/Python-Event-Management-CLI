import openpyxl as op
import sys , os ,colorama
import utility

name = sys.argv[1]

# workbook Defined Globally
wb = op.load_workbook("Data.xlsx")

user_type = "admin"

# Main Program
if __name__ == "__main__":
    utility.project_title('EVENT MANAGEMENT SYSTEM')
    text = f"Hello {name}, Welcome to the Admin's Dashboard"
    utility.header_title(text, len(text),down = False)
    text_1 = "🛡️ Admin Dashboard — Manage, Monitor, and Authorize Campus Events"
    utility.header_title(text_1, len(text_1), down = True )
    print("View and Aprrove Event Requests (Press 1)\n" \
                    "View All Sheduled Events         (Press 2)\n" \
                    "Organise a Event                (Press 3)\n" \
                    "Delete Any Event                (Press 4)\n" \
                    "Logout To Main Menu             (Press 5)\n")
    opt = utility.validate_numeric(action="option_menu")
    if opt == 1:
        while True:
            sheet = wb["Event"]
            sheet_1 = wb["Rejected"]
            utility.project_title('EVENT MANAGEMENT SYSTEM')
            text = 'Pending Requests'
            utility.header_title(text, len(text),down = True)            
            utility.table_display_event(sheet,name,type= None,role= "Admin")
            confirm = input(colorama.Fore.YELLOW + "\nDo you Want to get Details of Any Event To Approve/Reject \n"
                        "(Enter Y to Get Details or Enter key to exit): "+ colorama.Style.RESET_ALL).lower().strip()
            if confirm == 'y':
                utility.permit_event(sheet,sheet_1,name,wb)
                again = input(colorama.Fore.MAGENTA + "\nDo you want to review Another Event (Press 'Y' or 'N'): "+ colorama.Style.RESET_ALL).lower().strip()
                if again != "y":
                    print(colorama.Fore.MAGENTA + "\nReturning to Main Dashboard......" + colorama.Style.RESET_ALL)
                    os.system(f'python admin_dashboard.py {name}')
            else:
                print(colorama.Fore.MAGENTA + "\nReturning to Admin Dashboard..." + colorama.Style.RESET_ALL)
                os.system(f'python admin_dashboard.py {name}')

    elif opt == 2:
        sheet = wb["Event"]
        utility.clear_screen()
        utility.project_title('EVENT MANAGEMENT SYSTEM')
        text = 'Events Scheduled'
        utility.header_title(text, len(text),down = True)
        utility.table_display_event(sheet, name,type= "Showing",role="Admin_1")
        input(colorama.Fore.LIGHTMAGENTA_EX + "\nPress any Key to Return to Main Menu....." + colorama.Style.RESET_ALL)
        os.system(f'python admin_dashboard.py {name}')
    elif opt == 3:
        confirm = input(colorama.Fore.YELLOW  + "\nYou Have Choosen to Create A New Event.\n" \
                    "Do you want to Continue? (Press Y to Continue or Any other key to exit) " + colorama.Style.RESET_ALL).lower().strip()
        if confirm == 'y':
            utility.new_event(name,wb,role = "admin")
            os.system(f'python admin_dashboard.py {name}')
        else:
            print(colorama.Fore.LIGHTMAGENTA_EX +"\nReturning to admin Dashboard..." + colorama.Style.RESET_ALL)
            os.system(f'python admin_dashboard.py {name}')
    elif opt == 4:
        confirm = input(colorama.Fore.LIGHTBLUE_EX  + "\nYou Have Choosen to Cancel A Event.\n" \
                    "Do you want to Continue? (Press Y to Continue or Any other key to exit)" + colorama.Style.RESET_ALL).lower().strip()
        if confirm == 'y':
            sheet = wb["Event"]
            utility.project_title('EVENT MANAGEMENT SYSTEM')
            text = 'Events Scheduled'
            utility.header_title(text, len(text),down = True)
            utility.table_display_event(sheet, name,type= "Deleting",role="Admin_1")
            utility.delete_event(sheet,wb,role = "Admin")
            while True:
                print("\nGo to Main Menu (Press 1)\n" \
                            "Delete Any other Event (Press 2)\n")
                again = utility.validate_numeric(action="option_menu")
                if int(again) == 1:
                    input(colorama.Fore.LIGHTMAGENTA_EX +"\nEnter Any key to go to Main Menu......"+ colorama.Style.RESET_ALL)
                    os.system(f"python admin_dashboard.py {name}")
                    break
                elif int(again) == 2:
                    utility.table_display_event(sheet,name,type= "Deleting",role="Admin_1")
                    utility.delete_event(sheet,wb,role = "Admin")
                    continue
                else:
                    print("Invalid Input")
                    continue
        else:
            print(colorama.Fore.LIGHTMAGENTA_EX + "\nReturning to Admin Dashboard..."+ colorama.Style.RESET_ALL)
            os.system(f'python admin_dashboard.py {name}')
    elif opt == 5:
        print(colorama.Fore.LIGHTMAGENTA_EX + "Returing to Login Page...."+ colorama.Style.RESET_ALL)
        os.system(f"python main.py {name}")  
    else:
        print(colorama.Fore.RED + "Invalid Input Enter Again !!!" + colorama.Style.RESET_ALL)
        os.system(f"pyton admin_dashboard.py {name}")