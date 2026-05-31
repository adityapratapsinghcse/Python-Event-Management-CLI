'''
# Print Numbers from 1 to 10 using FOR Loop

for i in range(1,11,1):
    print(i)
'''

'''
# Print Even Numbers Between 1 and 20

for i in range(1,21,1):
    if i % 2 == 0:
        print(i)
    else:
        continue
'''

'''
# Print the first 5 Natural Numbers using While Loop

x = 0
while(x < 5):
    x = x + 1
    print(x)
'''

'''
# Print the elemets of list

a = [11,22,33,44,55]
for i in range(0,len(a),1):
    print(a[i])
'''

'''
# Sum of numbers from 1 to 10
sum = 0
for i in range(1,11,1):
    sum = sum + i

print(sum)
'''

'''
# Print Multiplicationtable of any given number

num = int(input("Enter the number: "))
for i in range(1,11,1):
    print(f"{i} * {num} = {i*num}")
'''

'''
# Reverse print from 10 to 1 using FOR loop

for i in range(10,0,-1):
    print(i)
'''

'''
# Reverse print from 10 to 1 using WHILE loop

x = 10
while(x > 0):
    print(x)
    x = x-1 
'''