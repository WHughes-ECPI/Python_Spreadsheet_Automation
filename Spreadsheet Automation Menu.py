# Spreadsheet Automation Menu Project
# Week 3 Function Addition
# Author: Will Hughes

from datetime import datetime

dataType = ""

# Converting function based off user selection of Data type
def convertData(dataToConvert):
   if dataType == "1":
      return (dataToConvert - 32) * 5 / 9
   elif dataType == "2":
      return dataToConvert / 2.205
   elif dataType == "3":
      return dataToConvert * 2.54

# Input Data Function
def getInput():
   entryCount = int(input("How many entries are you inputting?\n"))
   
   for entry in range(entryCount):
      entryDate = input("Enter a date:\n")
      
      # Set entry request based off data type selected
      if dataType == "1":
         entryValue = int(input("Enter the highest temp for the inputted date:\n"))
      elif dataType == "2":
         entryValue = int(input("Enter the weight in pounds for the inputted date:\n"))
      elif dataType == "3":
         entryValue = int(input("Enter the rainfall amount in inches for the inputted date:\n"))

      convertedValue = convertData(entryValue)

      print("The following was saved at", str(datetime.now()), ":")
      if dataType == "1":
         print(f"{entryDate}, {entryValue}F, {convertedValue}C")
      elif dataType == "2":
         print(f"{entryDate}, {entryValue}lbs, {convertedValue}kilos")
      elif dataType == "3":
         print(f"{entryDate}, {entryValue}inches, {convertedValue}cm")
   

print("Wilhug8130 Spreadsheet Automation Menu")

# Data Type selection option
print("Select the type of data to work with:")
print("1: Temperature (F to C)")
print("2: Weight (lbs to kilos)")
print("3: Rainfall Amount (in to cm)")
dataType = input()

# Error catch for improper entry
if dataType != "1" and dataType != "2" and dataType != "3":
   print("Error: Invalid selection")
else:
   # Dictionary implementation
   menuOptions = {
       "1": "Input Data",
       "2": "View Current Data",
       "3": "Generate Report"
       }

   print("Choose a number from the following options: ")

   for option in menuOptions:
      print(option, menuOptions[option])

   # Retrieve user input
   userChoice = input()

   if userChoice in menuOptions:
      print("You selected", userChoice, "at", str(datetime.now()))
   else:
      print("Error: Invalid choice selected")

   if userChoice == "1":
      getInput()
   else:
      print("Error: That functionality is not implemented yet")
