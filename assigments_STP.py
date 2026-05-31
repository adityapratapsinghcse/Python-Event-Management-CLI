import utility
import os , colorama

if __name__ == "__main__":
    utility.project_title("S T P 2 5".center(40))
    text = "STP 2025 ASSIGNMENT WITH SOLUTION"
    utility.header_title(text,len(text),down=True)
    print("\nWhich Assigment Do You want to See ?\n" \
            "\nFirst Day Assignment       (Press 1)\n" \
            "If Assignment              (Press 2)\n" \
            "List Assignment            (Press 3)\n" \
            "Loop Assignment            (Press 4)\n" \
            "List Project               (Press 5)\n" \
            "Exit to Main Menu          (Press 6)")
    while True:
        opt = utility.validate_numeric(action = "option_menu")
        if opt == 1:
            utility.clear_screen()
            text = "First Day Assignment"
            utility.header_title(text,len(text),down=True)
            utility.open_file("First_day.py")
        elif opt == 2:
            utility.clear_screen()
            text = "If Assignment"
            utility.header_title(text,len(text),down=True)
            utility.open_file("If_Assignment.py")
        elif opt == 3:
            utility.clear_screen()
            text = "List Assignment"
            utility.header_title(text,len(text),down=True)
            utility.open_file("list assignment.py")
        elif opt == 4:
            utility.clear_screen()
            text = "Loop Assignment"
            utility.header_title(text,len(text),down=True)
            utility.open_file("Loop.py")
        elif opt == 5:
            utility.clear_screen()
            text = "List Project"
            utility.header_title(text,len(text),down=True)
            utility.open_file("list_project.py")
        elif opt == 6:
            print(colorama.Fore.MAGENTA + "Returnig to Main Dashboard.........." + colorama.Style.RESET_ALL)
            os.system("python main.py")
        else:
            print(colorama.Fore.RED + "Invalid Choice!!  Try Again ........" + colorama.Style.RESET_ALL)
            continue