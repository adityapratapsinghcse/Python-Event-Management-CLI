import openpyxl as py
import utility , colorama , os
import pwinput

# Open the Workbook Globally
wb = py.load_workbook("Data.xlsx")

if __name__ == "__main__":
    utility.clear_screen()
    text = "Welcome to our Project"
    utility.header_title(text,len(text),down = True)
    print("\nWhat Do you Want to Do : \n" \
            "\nCheck Assignments of STP 2025            (Press 1)\n" \
            "Proceed To My EVENT MANAGAMENT SYSTEM      (Press 2)")
    choice = utility.validate_numeric(action= "option_menu")
    if choice == 1:
        print(colorama.Fore.GREEN + "Redirecting to the Assigments Of STP 25" + colorama.Style.RESET_ALL)
        os.system('python assigments_STP.py')
    elif choice == 2:
        while True:
            # Main program
            utility.project_title('EVENT MANAGEMENT SYSTEM')
            text = 'Welcome to the Login Page'
            utility.header_title(text, len(text),down = True)
            print("\nWhat do you want to do : \n" \
                    "\nLogin AS A Existing User     (Press 1)\n" \
                    "Register As a New User       (Press 2)")
            opted = utility.validate_numeric(action= "option_menu")
            if opted == 1:
                username = input("\nEnter your Username : ").lower()
                password = pwinput.pwinput(prompt="Enter YOur Password: ",mask= "*")
                sucess = utility.search_login_info(username,password,wb)

                # Breaks If Username and Password True And Return if not Trues
                if sucess:
                    break
                else:
                    input(colorama.Fore.MAGENTA +"\nPress Any key to Retry...")
            elif opted == 2:
                wb = py.load_workbook("Data.xlsx")
                utility.project_title("Event Management System")
                text = "Register Yourself"
                utility.header_title(text,len(text),down= True)
                utility.register_user(wb)
                input(colorama.Fore.BLUE + "\nPress Enter Key to Go to Main Menu......." + colorama.Style.RESET_ALL)
                os.system("python main.py")
                break
    else:
        input(colorama.Fore.RED + "Invalid Choice !!! Press Enter to Reload the Page" + colorama.Style.RESET_ALL)
        utility.clear_screen()
        os.system('python main.py')