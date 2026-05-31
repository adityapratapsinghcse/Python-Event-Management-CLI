'''
#  1. Create a list of 5 cities and print each city using a loop.

cities=["mumbai","delhi","kolkata","lucknow","jaipur"]

for city in cities:
    print(city)
'''
'''
# 2. Take a list of numbers and print only even numbers.

numbers = [1,2,3,4,5,6,7,8,9,10]

for num in numbers:
    if num % 2 == 0:
      print(num)
''' 
'''
#3.	Remove duplicates from a list.

my_list = [1,2,3,6,5,5,4,4,7,7]

unique_list = list(set(my_list))

print (unique_list)
'''
'''
# 4.	Sort a list in descending order.

numbers = [5,7,8,6,2,1,3]
numbers.sort(reverse=True)

print(numbers)
'''
'''
# 5.	Count how many times an element appears in a list.
my_list =[1,2,3,4,5,2,1,8]
element=2
count=my_list.count(element)

print(f"the element {element}appears {count}times in the my_list.")
'''
'''
#6. find the largest and smallest number in a list.

# Sample list of numbers
numbers = [10, 5, 23, 7, 89, 2, 14]

# Find the largest number
largest = max(numbers)

# Find the smallest number
smallest = min(numbers)

print(f"Largest number: {largest}")
print(f"Smallest number: {smallest}")
'''
'''
# 7. create a list from user input.

# Ask the user how many elements they want to add
n = int(input("How many elements do you want to add? "))

# Create an empty list
user_list = []

# Loop to take input n times
for i in range(n):
    element = input(f"Enter element {i + 1}: ")
    user_list.append(element)

print("Your list is:", user_list)
'''
'''
# 8. find all unique elements form a given list. 

# Given list
my_list = [1, 2, 2, 3, 4, 4, 5, 6, 1]

# Get unique elements using set
unique_elements = set(my_list)

print(unique_elements)
'''
'''
#9. reverse a list without using reverse() or slicing.
my_list = [1, 2, 3, 4, 5]

reversed_list = []

# Loop through the original list from the end to the start
for i in range(len(my_list) - 1, -1, -1):
    reversed_list.append(my_list[i])

print(reversed_list)
'''
'''
# 10. write a python program to sum all the items in a list.

# Sample list of numbers
numbers = [1, 2, 3, 4, 5]

# Calculate the sum using the built-in sum() function
total = sum(numbers)

print(f"The sum of the list items is: {total}")
'''

'''
# 11.	Write a Python program to count the number of strings where the string length is 2 or more and the first and last character are same from a given list of strings.
Sample List : ['abc', 'xyz', 'aba', '1221']
Expected Result : 2
# Sample list
words = ['abc', 'xyz', 'aba', '1221']

count = 0
for word in words:
    if len(word) >= 2 and word[0] == word[-1]:
        count += 1

print("Number of strings meeting the condition:", count)
'''