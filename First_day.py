# Write a script for output which is given below.
'''
print("'Welcome PHP'")
print('"Hello world"')
print("$Hello PHP$")
'''

# Write a program to convert this temperature into centigrade degrees.
'''
fahrenheit = float(input("Enter temperature in Fahrenheit: "))
celsius = (fahrenheit - 32) * 5 / 9
print(f"Temperature in Celsius = {celsius:.2f}")
'''
# Consider any integer value. Write a program to find out
'''
num = int(input("Enter an integer: "))
if num % 2 == 0:
    print(f"{num} is Even")
else:
    print(f"{num} is Odd")
'''
# Consider five digit number. Write program to calculate the sum of digits.
'''
num = int(input("Enter a five-digit number: "))
total = 0
for digit in str(num):
    total += int(digit)
print(f"Sum of digits = {total}")
'''