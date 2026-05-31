import openpyxl as op
import sys ,os
import tabulate as tb
import utility
import datetime
import colorama

name = sys.argv[1]

# Open the Workbook Globally
wb = op.load_workbook("Data.xlsx")

day = datetime.datetime.today().strftime('%A')
date = datetime.date.today()

# Main Program 
if __name__ == "__main__":
    sheet = wb["Event"]
    utility.project_title("Event Management System")
    text = f"Welcome {name}, Today is {day}, {date}"
    utility.header_title(text,len(text), down=True)
    print("Upcoming Approved Events:")
    utility.table_display_event(sheet,name,type=None,role="Student")
    print("Register for an Event            (Press 1)\n"\
          "Search Events by Keyword         (Press 2)\n"\
          "View My Registered Events        (Press 3)\n"\
          "Exit                             (Press 4)\n")
    opt = utility.validate_numeric(action = "option_menu")
    if opt == 1:
        sheet_1 = wb["Registered"]
        sheet_2 = wb["Event"]
        utility.project_title("Event Management System")
        text = "Register Yourself in the Event"
        utility.header_title(text,len(text),down= True)
        print(f"Your name : {name.upper()}")
        stu_id = utility.validate_numeric(action = "student_id")
        utility.table_display_event(sheet,name,type=None,role="Student")
        while True:
            event_id = utility.validate_numeric(action = "event_id")    
            utility.register_student(sheet_1,sheet_2,stu_id,event_id,name,wb)
            choice = input(colorama.Fore.RED + "Do you want to Register for any other Event? (Y/N) : "+colorama.Style.RESET_ALL).lower()
            if choice =="y":
                continue
            elif choice == "n":
                input("Press Enter to Returnig to Student Dashboard.......")
                os.system(f"python student_dashboard.py {name}")
            else:
                print("Invalid Input")
                continue
    elif opt == 2:
        sheet = wb["Event"]
        utility.serch_keyword(sheet)
        input("Press Enter to Return to Main Menu......")
        os.system(f"python student_dashboard.py {name}")                
    elif opt == 3: #show the events in which the studet registered
        sheet_1 = wb["Registered"]
        while True:
            student_id = utility.validate_numeric(action = "student_id")
            utility.show_registered(sheet_1,student_id)
            option = input("Do you want to Check for any other Student ID (Y/N) : ").lower()
            if option =="y":
                continue
            elif option == "n":
                input("Press Enter to Returnig to Student Dashboard.......")
                os.system(f"python student_dashboard.py {name}")
            else:
                print("Invalid Input")
                continue
    elif opt == 4:
        print("Returnig To the Main Menu............")
        os.system('python main.py')    
    else:
        print("Invalid Choice !!  Enter Correct Choice ")
        os.system(f"python student_dashboard.py {name}") 