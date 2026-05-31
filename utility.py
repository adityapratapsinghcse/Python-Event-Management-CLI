import tabulate as tb
import openpyxl as py 
import pyfiglet
import colorama
import datetime
import os
import re
import difflib
import pwinput



# Fucntion to Clear the Screen

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

# Fucnction to Display Program Title (EVENT MANAGEMENT PROJECT)
def project_title(title):
    clear_screen()
    colorama.init(autoreset=True)
    font_choice = "straight"
    ascii_art = pyfiglet.figlet_format(title, font=font_choice)
    print(colorama.Fore.CYAN + ascii_art)

# Function to Diplay Program Sub Titles 
def header_title(title,size,down):
    padding = (80 - size)//2
    print('=' * 80)
    print(' ' * padding + title + ' ' * padding)
    if down :
        print('=' * 80)
    else:
        pass

# Function to Validate Name of Event
def validate_name():
    while True:
        name = input("Enter The Name of Event: ").strip()
        if not name:
            print("Event name cannot be empty")
            continue
        if re.match(r"^(?!\d+$)[A-Za-z0-9 .'-]{3,30}$",name):
            return name
        print("!!!!!!!!Invalid Event Name!!!!\n" \
            "Enter Valid Event Name (Word Limit: 20 Words)")

# Fucntion to Validate Date Of Event
def validate_date():
    while True:
        time = input("Enter The Date of Event(Ex--> 09-09-2025): ").strip()
        try:
            time_event = datetime.datetime.strptime(time, "%d-%m-%Y")
            if time_event < datetime.datetime.now():
                print("Event Date Must be in Future")
            else:
                return time
        except ValueError:
            print("Invalid Date Format (DD-MM-YYYY)")

# Function to Validate Crowds Of Event
def validate_crowd():
    while True:
        crowd = input ("Enter The Expected Crowd of Event: ")
        if not crowd.isdigit():
            print("Enter a Valid Crowd like 10,100,250,1000")
            continue
        crowd_int = int(crowd)
        if crowd_int < 3:
            print("Enter Valid Crowd Size (More then 2 Members)")
        elif crowd_int < 2000:
            return crowd_int
        else:
            print("No Venue Available For this Much Crowd")
            
# Fucntion to Validate Purpose
def validate_reason():
    while True:
        reason = input("Enter the Reason/Purpose Of Event: ")
        if not reason:
            print("Event Reason/Purpose cannot be empty")
            continue
        if re.match(r"^(?!\d+$)[A-Za-z0-9 .'-,]{3,50}$",reason):
            return reason
        print("!!!!!!!!Invalid Purpose / Reason!!!!\n" \
            "Re-enter the Purpose / Reason (Word Limit: 50 Words)")

# Function to Validate Time
def validate_time():
    while True:
        user_input = input("Enter event start time (Ex--> 10:00 AM): ").strip().upper()
        if len(user_input.split()) != 2 or ':' not in user_input:
            print("Invalid input. Please enter time like 07:30 PM")
            continue
        try:
            event_time = datetime.datetime.strptime(user_input, "%I:%M %p").time()
            cutoff_time = datetime.time(20, 0)
            if event_time > cutoff_time:
                print("Too late. Contact the Admin Office For This Event Timings")
            else:
                return event_time
        except ValueError:
            print("Invalid format. Please enter time like 07:30 PM")

# Function to check Time as String or Normal Format From Excel    
def check_time(excel_value):
    if excel_value is None:
        return None
    elif isinstance(excel_value, datetime.time|datetime.datetime):
        return excel_value.strftime("%I:%M %p")
    elif isinstance(excel_value, str):
        return datetime.datetime.strptime(excel_value.strip().upper(), "%I:%M %p").strftime("%I:%M %p")
    else:
        return f"Unsupported time format: {excel_value}"

# Function to check Date as String or Normal Format From Excel 
def check_date(excel_value):
    if excel_value is None:
        return None
    if isinstance(excel_value, datetime.date|datetime.datetime):
        return excel_value.strftime("%d-%m-%Y")
    elif isinstance(excel_value, str):
        return datetime.datetime.strptime(excel_value.strip().upper(), "%d-%m-%Y").strftime("%d-%m-%Y")
    else:
        return f"Unsupported time format: {excel_value}"        
# Function to select Venue According to Crowd and availibility
def select_venue(crowd, timing, date, Workbook):
    sheet_venue = Workbook["Venue"]
    sheet_event = Workbook["Event"]

    # Collect all venues that can accommodate the crowd
    possible_venues = []
    for row in sheet_venue.iter_rows(min_row=2, values_only=True):
        capacity = row[0]
        venue_name = row[2]
        if capacity >= crowd:
            possible_venues.append((capacity, venue_name))
    # Sort venues by smallest capacity first
    possible_venues.sort(key=lambda x: x[0])

    # Format date and time for comparison
    if isinstance(date, str):
        date_str = date
    else:
        date_str = date.strftime("%d-%m-%Y")
    if isinstance(timing, str):
        timing_str = timing
    else:
        timing_str = timing.strftime("%I:%M %p")

    # Check each possible venue for availability
    for capacity, venue_name in possible_venues:
        booked = False
        for event_row in sheet_event.iter_rows(min_row=2, values_only=True):
            event_venue = event_row[7]
            event_time = check_time(event_row[6])
            event_date = check_date(event_row[2])
            if (
                venue_name == event_venue
                and event_time == timing_str
                and event_date == date_str
                and str(event_row[9]).lower() == "approved"
            ):
                booked = True
                break
        if not booked:
            return venue_name
    return None
                        
# Fucntion to Generate Event Id
def event_id(sheet):
    event_ids = []
    for row in sheet.iter_rows(min_row=2, max_col=1):  # Only check column A
        cell = row[0].value
        if cell is not None:
            try:
                event_ids.append(int(cell))
            except ValueError:
                continue
    return max(event_ids, default=0) + 1

# Function to Delete BOttom Most empty row
def clear_empty_space(sheet_1):
    while sheet_1.max_row > 1 and all(cell.value is None for cell in sheet_1[sheet_1.max_row]):
        sheet_1.delete_rows(sheet_1.max_row)

# Function to Create a New Event
def new_event(name,Workbook,role):
    project_title('EVENT MANAGEMENT SYSTEM')
    text = '🎉Create a New Event Request🎉'
    header_title(text, len(text),down = True)
    sheet_1 = Workbook["Event"]

    # It clears the the last empty row in our excel file
    clear_empty_space(sheet_1)

    # Taking Event Detils
    event_name = validate_name()
    event_date = validate_date()
    event_crowd = validate_crowd()
    event_reason = validate_reason()
    event_guest = input ("Enter Name of Cheif Guests (If any): ")
    event_timing = validate_time()
    # Selecting Venue According to Crowd
    venue = select_venue(event_crowd,event_timing,event_date,Workbook)
    if venue == None:
        print(colorama.Fore.RED +"\nNo Venue is Currently Available" + colorama.Style.RESET_ALL)
        print(colorama.Fore.YELLOW  + "\n!!!!!! Sorry, Your Request Can'nt Be Submmited At the Moment !!!!!!!" + colorama.Style.RESET_ALL)
    else:
        print(colorama.Fore.BLUE + f"\nSuggested Venue Based on Crowd: {venue}" + colorama.Style.RESET_ALL)
        # Generating a unique Event Id
        id = event_id(sheet_1)
        if str(role).lower() == "teacher":
            print(colorama.Fore.GREEN + "\n!!!!!!!Your Request For the Event Is Submiited For Approval !!!!!!!" + colorama.Style.RESET_ALL)
            sheet_1.append([id,event_name,event_date,event_crowd,
                        event_reason,event_guest,event_timing,venue,name,"Pending",0])
        elif str(role).lower() == "admin":
            print(colorama.Fore.GREEN + "\n!!!!!!! Your Event Is Sheduled Succesfully !!!!!!!" + colorama.Style.RESET_ALL)
            sheet_1.append([id,event_name,event_date,event_crowd,
                        event_reason,event_guest,event_timing,venue,name,"Approved",0])
        Workbook.save("Data.xlsx")

    input(colorama.Fore.MAGENTA + "To return Main Menu, press Enter..." + colorama.Style.RESET_ALL)

# Function to Search Login Info Of User
def search_login_info(username, password,wb):
    found_user = False
    for role in ["Teacher","Admin","Student"]:
        # Changes the Role on Next Run For Serching 
        sheet = wb[role] 
        for row in sheet.iter_rows(min_row=2, values_only=True):
            # checks Username And Password with Database And Redirecting
            if row[2] == username: 
                found_user = True
                if row[3] == password:
                    if role == "Teacher":
                        os.system(f"python teacher_dashboard.py {row[1]}")
                    elif role == "Admin":
                        os.system(f"python admin_dashboard.py {row[1]}")
                    elif role == "Student":
                        os.system(f"python student_dashboard.py {row[1]}")
                    return True
    if found_user:        
        print(colorama.Fore.RED +"Wrong Password" + colorama.Style.RESET_ALL)
        return False
    else:
        print(colorama.Fore.RED + "Username Not Found" + colorama.Style.RESET_ALL) 
        return None
    
# Function to Show The Events
def table_display_event(sheet_1, name,type,role):
    role = str(role)
    type = str(type)
    name = str(name)
    upcoming_events = []
    if role.lower() == "teacher":
        headers = ["Event ID","Name of Event","Date of Event","Time of Event","Venue","Status"]
    elif role.lower() == "admin":
        headers = ["Event ID","Event Name","Date","Coordinator","Venue"]
    elif role.lower() == "admin_1":
        if type.lower() == "deleting":
            headers = ["Event ID","Event Name","Date","Time","Coordinator","Venue","Status"]
        elif type.lower() == "showing":
            headers = ["Event ID","Event Name","Date","Time","Coordinator","Venue","Status","Students Registered"]
    elif role.lower() == "student":
        headers = ["Event ID","Event Name","Date","Venue","Time","Capacity","Registered Students"]
    data = []
    for row in sheet_1.iter_rows(min_row=2, values_only=True):
        if role.lower() == "teacher":
            if str(row[8]).lower() == str(name).lower():  # 9th column is coordinator name
                if type.lower() == "deleting":
                    data.append([row[0],row[1],row[2],row[6],row[7],row[9],])
                elif type.lower() == "showing":
                    if str(row[9]).lower() == "pending":
                        data.append([row[0],row[1],row[2],row[6],row[7],row[9],row[10]])
        elif role.lower() == "admin":
            if str(row[9]).lower() == "pending": # Status
                data.append([row[0], row[1], row[2], row[8], row[7]])
        elif role.lower() == "admin_1":
            if type.lower() == "showing":
                if str(row[9]).lower() =="approved":
                    data.append([row[0], row[1], row[2], row[6], row[8], row[7],row[9]])
            elif type.lower() == "deleting":
                if str(row[9]).lower() != "rejected":
                    data.append([row[0], row[1], row[2], row[6], row[8], row[7],row[9]])
        elif role.lower() == "student":
            event_date = datetime.datetime.strptime(check_date(row[2]), "%d-%m-%Y").date()
            countdown = (event_date - datetime.date.today()).days
            if str(row[9]).lower() == "approved" and countdown >= 0:
                upcoming_events.append([row[0],row[1],event_date,row[7],row[6],row[3],row[10]])
            upcoming_events.sort(key=lambda x: x[2])
            data = upcoming_events[:5]
    if data:
        print(tb.tabulate(data,headers=headers,tablefmt="fancy_grid"))
    else:
        if role.lower() == "teacher":
            print(colorama.Fore.RED  +"No events found under your name" + colorama.Style.RESET_ALL)
        elif role.lower() == "admin":
            print(colorama.Fore.YELLOW + "✅ No pending requests found" + colorama.Style.RESET_ALL)

# Function to Delete the Event
def delete_event(sheet_2,workbook,role):
    while True:
        id_cancel = input(colorama.Fore.YELLOW +"\nEnter Event ID to Cancel : " + colorama.Style.RESET_ALL)
        if not id_cancel.isdigit():
            print(colorama.Fore.RED + "Invalid Event ID. Please enter a numeric value." + colorama.Style.RESET_ALL)
            continue
        found = False
        for row in sheet_2.iter_rows(min_row=2):
            if row[0].value == int(id_cancel):
                found = True
                if str(role).lower() == "teacher":
                    if str(row[9].value).lower() == "pending":
                        sheet_2.delete_rows(row[0].row)
                        clear_empty_space(sheet_2)
                        workbook.save("Data.xlsx")
                        print(colorama.Fore.GREEN  + "Event cancelled successfully." + colorama.Style.RESET_ALL)
                        return False
                    else:
                        print(colorama.Fore.RED + f"Sorry Can not Cancel Event It is Already {row[9].value}")
                        return False
                elif str(role).lower() == "admin":
                    if str(row[9].value).lower() != "rejected":
                        sheet_2.delete_rows(row[0].row)
                        clear_empty_space(sheet_2)
                        workbook.save("Data.xlsx")
                        print(colorama.Fore.RED + "Event cancelled successfully." + colorama.Style.RESET_ALL)
                        return False
                    else:
                        print(colorama.Fore.RED + f"Sorry Can not Cancel Event It is Already {row[9].value}" + colorama.Style.RESET_ALL)
                        return False

        if not found:
            print(colorama.Fore.RED + "Event ID not found or not under your name." + colorama.Style.RESET_ALL) 

# Function to Show Detail of event and approve/reject them
def permit_event(sheet,sheet_1,name,wb):
    while True:
        check_id = input(colorama.Fore.LIGHTBLUE_EX + "\nEnter the Event Id of Event to get more Detail : " + colorama.Style.RESET_ALL)
        if not check_id.isdigit():
            print(colorama.Fore.RED + "Invalid input. Please enter a valid integer Event Id." + colorama.Style.RESET_ALL)
            continue
        event = False
        for row in sheet.iter_rows(min_row=2):
            if int(check_id) == int(row[0].value):
                if row[9].value == "Pending":
                    event = True
                    details = [
                        ["Event ID", row[0].value],
                        ["Name of Event", row[1].value],
                        ["Date of Event", check_date(row[2].value)],
                        ["Time of Event", check_time(row[6].value)],
                        ["Crowd of Event", row[3].value],
                        ["Purpose of Event", row[4].value],
                        ["Chief Guest", row[5].value],
                        ["Venue", row[7].value],
                        ["Coordinator", row[8].value],
                        ["Status", row[9].value],
                    ]
                    print(tb.tabulate(details, tablefmt="fancy_grid"))
                    while True:
                        ans = input(colorama.Fore.YELLOW + "\n [A] Approve    [R] Reject   [E] Exit\n"
                                    "Enter Your Input: " + colorama.Style.RESET_ALL).lower()
                        if ans == "a":
                            row[9].value = "Approved"
                            print(colorama.Fore.GREEN + "Your Event is Approved" + colorama.Style.RESET_ALL)
                            wb.save("Data.xlsx")
                            return False
                        elif ans == "r":
                            row[9].value = "Rejected"
                            print(colorama.Fore.GREEN + "Your Event is Rejected" + colorama.Style.RESET_ALL)
                            sheet_1.append([cell.value for cell in row] + [name])
                            sheet.delete_rows(row[0].row)
                            clear_empty_space(sheet)
                            wb.save("Data.xlsx")
                            return False
                        elif ans == "e":
                            os.system(f"python admin_dashboard.py {name}")
                        else:
                            print(colorama.Fore.RED + "Invalid input. Please enter 'A' to Approve or 'R' to Reject." + colorama.Style.RESET_ALL)
                            continue
                else:
                    print(colorama.Fore.BLUE + f"This Event is Already {row[9].value}" + colorama.Style.RESET_ALL)
        if not event:
            print(colorama.Fore.RED + "Invalid Input (Event Id Not Found)" + colorama.Style.RESET_ALL)

# Function To Do the Registration OF Student
def register_student(sheet_1,sheet_2,stu_id,event_id,name,wb):
        today_date = datetime.date.today()
        found = True
        for row_1 in sheet_2.iter_rows(min_row=2):
                if row_1[0].value == event_id:
                    found = False
                    event_date = datetime.datetime.strptime(check_date(row_1[2].value), "%d-%m-%Y").date()
                    if str(row_1[9].value).lower() == "approved" :
                        if event_date >= today_date:
                            if int(row_1[10].value) <= int(row_1[3].value):
                                registered = False
                                for row_2 in sheet_1.iter_rows(min_row=2,values_only=True):
                                    if row_2[0] == stu_id and row_2[1] == event_id:
                                        registered = True                                    
                                if registered:
                                    print("You have Already Registered For this Event")
                                else:
                                    sheet_1.append([stu_id,event_id,name,row_1[7].value,str(today_date)])
                                    row_1[10].value = int(row_1[10].value) + 1
                                    print(f"You are approved for The {row_1[1].value} Event")
                                    wb.save("Data.xlsx")
                            else:
                                print("Can not register to this event it is Already Filled ")
                        else:
                            print("Event Already Passeed")
                    else:
                        print("Event Not Yet Approved")
                    break
        if found:
            print("Invalid Input")

# Function To search A Keyword
def serch_keyword(sheet):
        event_map = {}
        query = input("Enter the Keyword to Search : ") .lower()
        for row in sheet.iter_rows(min_row=2,values_only=True):
            if len(row) > 9 and row[1] and row[4]: 
                if str(row[9]).lower() == "approved":
                    search_str = f"{row[1]} {row[4]}".lower()
                    event_map[search_str]  = row
        matches = difflib.get_close_matches(query,event_map.keys(),n=3,cutoff=0.2)
        if matches:
            for match in matches: 
                row = event_map[match]
                print("Event Found\n"
                    f"\nEvent Id : {row[0]}"
                    f"\nEvent Name : {row[1]}" 
                    f"\nCoordinator : {row[8]}" 
                    f"\nVenue : {row[7]}" 
                    f"\nStatus : {row[9]}") 
        else:
            print("No Matching Event Found With this Keyword")

# Fucntion To show th List of Registered Students
def show_registered(sheet_1,student_id):
        filtered_rows = []
        data = []
        header = ["Event ID","Venue","Date Of Registration"]
        for row in sheet_1.iter_rows(min_row=2,values_only=True):
            if row[0] == student_id:
                filtered_rows.append(row)    
        if filtered_rows:
            for rows in filtered_rows:
                data.append([row[1],row[3],row[4]])
            print(tb.tabulate(data,headers= header,tablefmt="fancy_grid"))
        else:
            print("You Are Not Registered In Any Events")

# Function to Validate The Input
def validate_numeric(action):
    while True:
        if action.lower() == "student_id": 
            text = "Enter the Student id: "
            end = "Invalid Student ID"
        elif action.lower() == "option_menu":
            text = "Enter Your Choice: "
            end = "Invalid Choice: "
        elif action.lower() == "event_id":
            text = "Enter the Event Id to Register : "
            end = "Invalid Event ID"
        id =input(colorama.Fore.YELLOW + f"\n{text}"+ colorama.Style.RESET_ALL)
        if id.isdigit():
            return int(id)
        else:
            print(colorama.Fore.RED + f"{end}" + colorama.Style.RESET_ALL)
            continue

# Fucntion to Open File
def open_file(filename):  
        file = open(filename,"r",encoding="utf-8")
        lines = file.read()
        print(lines)
        input(colorama.Fore.MAGENTA + "Press Enter To Go the Main Page.........." + colorama.Style.RESET_ALL)
        os.system("python assigments_STP.py")

# Function to Create a registration
def register_user(workbook):
    while True:
        name = input("Enter Your name : ").strip()
        if name.isalpha():
            break
        else:
            print(colorama.Fore.RED + "\nInvalid Name !!! Enter Name in Alphabets only" + colorama.Style.RESET_ALL)
    while True:
        mobile_num = input("Enter Your Phone Number(India) : +91")    
        if mobile_num.isdigit() and len(mobile_num) < 11:
            break
        elif len(mobile_num) > 10:
            print(colorama.Fore.RED + "\nInvalid Mobile Number (Enter a 10 Digit Mobile number)" + colorama.Style.RESET_ALL)
        else:
            print(colorama.Fore.RED + "\nInvalid Mobile Number !! Please Enter only Digits" + colorama.Style.RESET_ALL)
    roles = ["Teacher","Student"]
    while True:
        print("\nRegister Yourself As a Teacher   (Press 1)\n"
              "Register Yourself As a Student   (Press 2)\n")
        choice = validate_numeric("option_menu")
        if choice  not in [1,2]:
            print(colorama.Fore.RED + "\nInvalid Choice !! Please Enter From 1 or 2" + colorama.Style.RESET_ALL)
        if choice == 1:
            role_chosen = "Teacher"
            break
        else:
            role_chosen = "Student"
            break
    while True:
        username = input("\nEnter your Username: ").strip().lower()
        sheet = workbook[role_chosen]
        username_exists = False
        for row in sheet.iter_rows(min_row=2, values_only=True):
            if str(row[2]).lower() == username:
                username_exists = True
                break
        if username_exists:
            print(colorama.Fore.RED + "\nThis Username Is Not available. Choose another Username.\n" + colorama.Style.RESET_ALL)
        else:
            break
    while True:
        password = pwinput.pwinput(prompt="Enter the Password: ",mask="*")
        confirm_password = pwinput.pwinput(prompt="Reconfirm Your Password: ",mask="*")
        if password != confirm_password:
            print(colorama.Fore.RED + "\nPasswords Don't Match..try again" + colorama.Style.RESET_ALL)
        else:
            break
    clear_empty_space(sheet)
    sheet.append([event_id(sheet), name, username, password])
    workbook.save("Data.xlsx")
    print(colorama.Fore.MAGENTA +  f"\nAccount Created Succesfully as a {role_chosen}!!" + colorama.Style.RESET_ALL)