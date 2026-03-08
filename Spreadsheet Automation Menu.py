# Spreadsheet Automation Menu Project
# Author: Will Hughes

from datetime import datetime

print("Wilhug8130  Spreadsheet Automation Menu")

# Present menu to user
print("Choose a number from the following options: ")
print("1. Input Data")
print("2. View Current Data")
print("3. Generate Report")

# The next line retrieves the inputted option and stores
# into the variable called "user_choice"
user_choice = input()

# Week 1 Assignment requirement - output user choice with current date/time
print("You selected ", user_choice, " at ", str(datetime.now()))
