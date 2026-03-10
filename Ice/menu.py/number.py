num_1 = input("Please enter a number: ")
num_2 = input("Please enter another number: ")
num_3 = input("Please enter a third number: ")
num_4 = input("Please enter a fourth number: ")
num_5 = input("Please enter a fifth number: ")
num_6 = input("Please enter a sixth number: ")
num_7 = input("Please enter a seventh number: ")
num_8 = input("Please enter an eighth number: ")

sum = int(num_1) + int(num_2) + int(num_3) + int(num_4) + int(num_5) + int(num_6) + int(num_7) + int(num_8)
average = sum / 8
largest = max(int(num_1), int(num_2), int(num_3), int(num_4), int(num_5), int(num_6), int(num_7), int(num_8))
sorted_list = sorted([int(num_1), int(num_2), int(num_3), int(num_4), int(num_5), int(num_6), int(num_7), int(num_8)])

print(f"The sum of the numbers is: {sum}")
print(f"The average is: {average}")
print(f"The largest number is: {largest}")
print(f"The sorted list is: {sorted_list}")