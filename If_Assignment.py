'''
#Program to check if a number is positive or negative

num = int(input("Enter the Number: "))
if(num > 0):
    print("Given Number is Positive")
elif(num < 0):
    print("Given Number is Negative")
else:
    print("Invalid Input")
'''

'''
#Program to check if a number is even or odd  

num = int(input("Enter the Number: "))
if (num % 2 == 0):
    print("Given Number is a Even Number")
else:
    print("Given Number is a Odd Number")
'''

'''
#Program to find the greatest of two numbers

num_1 = int(input("Enter the First Number: "))
num_2 = int(input("Enter the Second Number: "))
if (num_1 > num_2):
    print(f"{num_1} is Greatest")
elif(num_1 == num_2):
    print("Both Numbers are equal")
else:
    print(f"{num_2} is Greatest")

'''

'''
#Program to check whether a number is divisible by 5 and 11

num = int(input("Enter the Number: "))
if (num % 5 == 0):
    if (num % 11 == 0):
        print("Given Number is divisible by 5 and 11 both")
    else:
        print("Given Number is divisible by 5 but not by 11")
else:
    print("Given Number is not divisible by 5")
'''

'''
#Program to check whether a year is a leap year

year = int(input("Enter a year: "))
# if divisible by 4, check further
if (year % 4 == 0): 
    # if divisible by 100, check
    if (year % 100 == 0): 
        # if divisible by 400 ->  Leap Year
        if(year % 400 == 0):
            print("Given Year is a Leap Year")
        # else -> Not a Leap Year
        else: 
            print("Given year is not a Leap Year")
    # if not divisible by 100 -> Leap Year
    else:
        print("Given year is a Leap Year")
# if not divisible by 4 -> Not a Leap Year
else:
    print("Given year is not a Leap Year")
'''

'''
#Program to display a message according to the percentage obtained in 5 subjects

sub_1 = int(input("Enter the Marks of First Subject: "))
sub_2 = int(input("Enter the Marks of Second Subject: "))
sub_3 = int(input("Enter the Marks of Third Subject: "))
sub_4 = int(input("Enter the Marks of Fourth Subject: "))
sub_5 = int(input("Enter the Marks of Fifth Subject: "))
sum = sub_1 + sub_2 + sub_3 + sub_4 + sub_5
perct = sum / 5
if (perct >= 91 and perct <= 100):
    print("COngratulations,Keep It Up !!. You got A grade") 
elif (perct >= 76 and perct <= 90):
    print("Good,Can Be Impoved More !!. You Got B Grade")
elif (perct >= 60 and perct <= 75):
    print("Satisfactory,Need Improvement !!. You Got C Grade")
else:
    print("You are Fail")
'''

'''
# Program to check the number if handsome or not.

num = int(input("Enter the Number: "))
if num <= 2:
    print("Not a Handsome Number")
elif (num % 2 == 1):
    print("It is a Handsome Number")
'''

'''
# Program to find the reverse number of the given number
# Also check the given Number is Palindrome or not

num = int(input("Enter the Number: "))
copy_num = num
reversed_num = 0
while num > 0:
    digit = num % 10
    reversed_num = (reversed_num*10) + digit
    num = num // 10      
 
if reversed_num == copy_num:
    print("Given Number is Palindrome Number")
else:
    print("Given Number is Not a Palindrome Number")
'''

'''
# Program to input a character and check if it is  Vowel then display 
# a Message “You have input, Vowel” else display “This is not a Vowel”.

char = input("Enter the Character: ").lower()
vowel = ['a','e','i','o','u']

if char in vowel:
    print("It is a Vowel")
else:
    print("It is not a Vowel")
'''

'''
# Program to Calculate gross salary of a employe  

sal = int(input("Enter the Basic Salary: "))
da,hra = 0,0
if (sal <= 2000):
    da = sal * 0.1
    hra = sal * 0.2
    gross = sal + da + hra
elif (sal > 2000 and sal <=5000):
    da = sal * 0.2
    hra = sal * 0.3
    gross = sal + da + hra
elif (sal > 5000 and sal <=10000):
    da = sal * 0.3
    hra = sal * 0.4
    gross = sal + da + hra
elif (sal > 10000):
    da = sal * 0.5
    hra = sal * 0.5
    gross = sal + da + hra

print(f"Gross Salaray is {gross}")
'''

