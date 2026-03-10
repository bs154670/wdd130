valid_input = False
x = 0

while not valid_input:
    x = float(input("Enter a positive number: "))
    if x > 0:
        valid_input = True
    else: 
        print("That is not valid input. Try again.")

print(f"{x} is indeed a positive number!")







# while True: 
#     x = float(input("enter a number: "))
#     if x > 5:
#         print("That is a high number!")
#     else:
#         break

#     print("Let's try another...")

# print("goodbye")