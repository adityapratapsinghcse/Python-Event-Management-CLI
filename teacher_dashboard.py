import openpyxl as op
import sys,os,colorama
import utility

name = sys.argv[1]

# Workbook Defined GLobally
workbook = op.load_workbook("Data.xlsx")

# Main Program 
if __name__ == "__main__":
    utility.project_title('EVENT MANAGEMENT SYSTEM')
    text = f"Hello {name},Welcome to the Teacher's Dashboard"
    utility.header_title(text, len(text),down = False)
    text_1 = "🎓 Teacher Dashboard - Manage Events, Approvals & More"
    utility.header_title(text_1, len(text_1), down = True )
    print("Host a New Event         (Press 1)\n"\
                    "Cancel an Existing Event (Press 2)\n"\
                    "View Pending Approvals   (Press 3)\n"\
                    "Exit                     (Press 4)\n")
    opt = int(input(colorama.Fore.YELLOW + "\nEnter Your Choice : " + colorama.Style.RESET_ALL))
    if opt == 1:
        confirm = input(colorama.Fore.YELLOW + "\nYou Have Choosen to Create A New Event.\n" \
                    "Do you want to Continue? (Press Y to Continue or Any other key to exit)" + colorama.Style.RESET_ALL).lower().strip()
        if confirm == 'y':
            utility.new_event(name,workbook,role = "teacher")
            os.system(f'python teacher_dashboard.py {name}')
        else:
            print(colorama.Fore.LIGHTMAGENTA_EX +"Returning to Teacher Dashboard..." + colorama.Style.RESET_ALL)
            os.system(f'python teacher_dashboard.py {name}')
    elif opt == 2:
        confirm = input(colorama.Fore.YELLOW + "\nYou Have Choosen to Cancel A Event.\n" \
                    "Do you want to Continue? (Press Y to Continue or Any other key to exit) " + colorama.Style.RESET_ALL).lower().strip()
        if confirm == 'y':
            sheet = workbook["Event"]
            utility.project_title('EVENT MANAGEMENT SYSTEM')
            text = 'Status of Events Scheduled'
            utility.header_title(text, len(text),down = True)
            utility.table_display_event(sheet,name,type= "Deleting",role="Teacher")
            utility.delete_event(sheet,workbook,role="Teacher")
            while True:
                print("\nGo to Main Menu (Press 1)\n" \
                    "Delete Any other Event (Press 2)\n")
                again = utility.validate_numeric(action="option_menu")
                if again == 1:
                    input(colorama.Fore.LIGHTMAGENTA_EX +"Enter Any key to go to Main Menu......" + colorama.Style.RESET_ALL)
                    os.system(f"python teacher_dashboard.py {name}")
                    break
                elif again == 2:
                    utility.table_display_event(sheet,name,type= "Deleting",role="Teacher")
                    utility.delete_event(sheet,workbook,role = "Teacher")
                    continue
                else:
                    print(colorama.Fore.RED + "Invalid Input" + colorama.Style.RESET_ALL)
                    continue
        else:
            print(colorama.Fore.LIGHTMAGENTA_EX +"Returning to Teacher Dashboard..." + colorama.Style.RESET_ALL)
            os.system(f'python teacher_dashboard.py {name}')
    elif opt == 3:
        sheet = workbook["Event"]
        utility.table_display_event(sheet,name,type= "Showing",role="Teacher")
        input(colorama.Fore.LIGHTMAGENTA_EX + "Enter any key to Go to Dashboard......" + colorama.Style.RESET_ALL)
        os.system(f"python teacher_dashboard.py {name}")
    elif opt == 4:
        os.system("python main.py")
    else:
        input(colorama.Fore.RED + "Invalid Input !!! Enter to Retry...." + colorama.Style.RESET_ALL)
        os.system(f"python teacher_dashboard.py {name}")