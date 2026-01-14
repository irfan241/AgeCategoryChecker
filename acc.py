"""
AgeCategoryChecker Program

This program takes age as input from the user
and determines the age category based on defined conditions.
"""

# Ask the user to enter their age and convert it to an integer
age = int(input("Enter your age: "))

# Check the age range and print the corresponding category
if age < 13:
    # Age less than 13
    print("Child")
elif 13 <= age <= 19:
    # Age between 13 and 19
    print("Teenager")
elif 20 <= age <= 59:
    # Age between 20 and 59
    print("Adult")
else:
    # Age 60 and above
    print("Senior Citizen")
