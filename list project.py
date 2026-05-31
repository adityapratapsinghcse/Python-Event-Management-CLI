#========LIST PROJECT==========


emp_details = [
    [101, 104, 107, 109, 103],
    ["Bhanu", "Rana", "Bhanu", "Harsh", "Kirti"],
    [3000, 7000, 6000, 12000, 11000],
    ["Kanpur", "Prayagraj", "Lucknow", "Delhi", "Prayagraj"]
]

def append_employee():
    emp_id = int(input("Enter your ID: "))
    name = input("Enter your Name: ")
    salary = int(input("Enter your Salary: "))
    city = input("Enter your City: ")
    emp_details[0].append(emp_id)
    emp_details[1].append(name)
    emp_details[2].append(salary)
    emp_details[3].append(city)
    print("Employee added.")

def insert_employee():
    index = int(input("Enter position (Index): "))
    emp_id = int(input("Enter your ID: "))
    name = input("Enter your Name: ")
    salary = int(input("Enter your Salary: "))
    city = input("Enter your City: ")
    for i, val in enumerate([emp_id, name, salary, city]):
        emp_details[i].insert(index, val)
    print("Employee inserted.")

def delete_employee():
    print("1. Delete By ID")
    print("2. Delete By Name")
    print("3. Delete By Salary")
    choice = input("Enter your choice: ")

    if choice == '1':
        emp_id = int(input("Enter Employee ID to delete: "))
        if emp_id in emp_details[0]:
            index = emp_details[0].index(emp_id)
            for row in emp_details:
                row.pop(index)
            print("Deleted successfully.")
    elif choice == '2':
        name = input("Enter Employee Name to delete: ")
        if name in emp_details[1]:
            index = emp_details[1].index(name)
            for row in emp_details:
                row.pop(index)
            print("Deleted successfully.")
    elif choice == '3':
        salary = int(input("Enter Salary: "))
        print("i. Greater than")
        print("ii. Less than")
        print("iii. Equal to")
        print("iv. Not equal to")
        condition = input("Enter your choice: ")
        indices = []
        for i, sal in enumerate(emp_details[2]):
            if (condition == 'i' and sal > salary) or \
               (condition == 'ii' and sal < salary) or \
               (condition == 'iii' and sal == salary) or \
               (condition == 'iv' and sal != salary):
                indices.append(i)
        for i in sorted(indices, reverse=True):
            for row in emp_details:
                row.pop(i)
        print("Matching entries deleted.")

def search_employee():
    print("1. Search By ID")
    print("2. Search By Name")
    print("3. Search By Salary")
    print("4. Search By City")
    choice = input("Enter your choice: ")

    if choice == '1':
        emp_id = int(input("Enter Employee ID to search: "))
        if emp_id in emp_details[0]:
            index = emp_details[0].index(emp_id)
            print_employee(index)
    elif choice == '2':
        name = input("Enter Employee Name to search: ")
        for i, n in enumerate(emp_details[1]):
            if n == name:
                print_employee(i)
    elif choice == '3':
        salary = int(input("Enter Salary to search: "))
        print("i. Greater than")
        print("ii. Less than")
        print("iii. Equal to")
        print("iv. Not equal to")
        cond = input("Enter your choice: ")
        for i, sal in enumerate(emp_details[2]):
            if (cond == 'i' and sal > salary) or \
               (cond == 'ii' and sal < salary) or \
               (cond == 'iii' and sal == salary) or \
               (cond == 'iv' and sal != salary):
                print_employee(i)
    elif choice == '4':
        city = input("Enter City to search: ")
        for i, c in enumerate(emp_details[3]):
            if c.lower() == city.lower():
                print_employee(i)

def print_employee(index):
    print(f"ID: {emp_details[0][index]}, Name: {emp_details[1][index]}, Salary: {emp_details[2][index]}, City: {emp_details[3][index]}")

# -------- Main Menu ---------
while True:
    print("\n1. Append")
    print("2. Insert")
    print("3. Delete")
    print("4. Search")
    choice = input("Enter your choice: ")

    if choice == '1':
        append_employee()
    elif choice == '2':
        insert_employee()
    elif choice == '3':
        delete_employee()
    elif choice == '4':
        search_employee()
    else:
        print("Invalid choice")

    cont = input("Do you want to continue? (y/n): ")
    if cont.lower() != 'y':
        break
