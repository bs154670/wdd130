# What is the age of the first rider? 
# What is the height of the first rider? 
# Is there a second rider (yes/no)? 
# What is the age of the second rider? 
# What is the height of the second rider? 
# Welcome to the ride. Please be safe and have fun!

print("Welcome to the rollercoaster!")
age = int(input("What is your age? "))
height = int(input("What is your height in inches? "))
second_rider = input("Is there a second rider (yes/no)? ").lower()
if age >= 12 and height >= 62:
  print("You can ride the rollercoaster!")
elif age < 12 and height >= 62:
  print("You cannot ride the ride.")
elif age >= 12 and height < 62:
  print("You cannot ride the ride.")
else:  print("You cannot ride the ride.")

if second_rider == "yes":
  age2 = int(input("What is the age of the second rider? "))
  height2 = int(input("What is the height of the second rider? "))
  if age2 >= 18 and height2 >= 36:
    print("You can ride the rollercoaster!")
  elif age2 < 18 and height2 >= 36:
    print("You cannot ride the ride.")
  elif age2 >= 18 and height2 < 36:
    print("You cannot ride the ride.")
  else:  print("You cannot ride the ride.")