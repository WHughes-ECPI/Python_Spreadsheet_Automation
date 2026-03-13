# Spreadsheet Automation Menu Project
# Week 2 Alterations
# Author: Will Hughes

from datetime import datetime

print("Wilhug8130  Spreadsheet Automation Menu")

# Dictionary implementation
menu_options = {
    "1": "Input Data",
    "2": "View Current Data",
    "3": "Generate Report"
    }

print("Choose a number from the following options: ")

# Loop variable represents each menu option in the dictionary
for option in menu_options:
   print(option, menu_options[option])

# Retrieve user input
user_choice = input()

if user_choice in menu_options:
    print("You selected option", user_choice, "at", str(datetime.now()))
else:
    print("Error: Invalid choice selected")
