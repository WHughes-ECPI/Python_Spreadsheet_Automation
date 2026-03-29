# Spreadsheet Automation Menu Project
# Week 4 CSV Generation
# Author: Will Hughes

from datetime import datetime

dataType = ""

# Convert Data Function
# Converting function based off user selection of Data type
def convertData(dataToConvert, dataType):
   if dataType == "1":
      return (dataToConvert - 32) * 5 / 9
   elif dataType == "2":
      return dataToConvert / 2.205
   elif dataType == "3":
      return dataToConvert * 2.54

# Input Data Function
def getInput(filePath, dataType):
   try:
      entries = int(input("How many entries will be entered?"))

      # Loop variable represenets the current number of entries
      for i in range(entries):
         dateEntered = input("Enter a date:\n")

         if dataType == "1":
            originalValue = float(input("Enter the highest temperature for the entered date:\n"))
         elif dataType == "2":
            originalValue = float(input("Enter the weight in pounds for the entered date:\n"))
         elif dataType == "3":
            originalValue = float(input("Enter the length in inches for the entered date:\n"))

         convertedValue = convertData(originalValue, dataType)
         csvData = f"{dateEntered}, {originalValue}, {convertedValue}"

         insertData(filePath, csvData)

         print("The following data was saved at", datetime.now())
         print(csvData)
   except Exception as e:
      print("Error during input:", e)

# Insert Data Function
# Will add data to CSV file or create CSV file if not already existing
def insertData(filePath, csvString):
   try:
      with open(filePath, "a") as dataFile:  # "a" creates file if not already existing
          dataFile.write(csvString + "\n")
      return True
   except Exception as e:  # Error catching incase something goes wrong
      print("Error writing to file:", e)
      return False

# View Data Function
# Function displays the contents of the csv file
def viewData(filePath):
   try:
      print("The file", filePath)
      with open(filePath, "r") as dataFile:
         for line in dataFile:
            print(line.strip())
   except Exception as e:
      print("Error reading file:", e)

# Data Type Selection Function
def chooseDataType():
   print("Select the type of data to work with:")
   print("1: Temperature (F to C)")
   print("2: Weight (lbs to kilos)")
   print("3: Rainfall Amount (in to cm)")
   dataType = input()

   # Error catch for improper entry
   if dataType in ["1", "2", "3"]:
      return dataType
   else:
      print("Error: Invalid selection.")
      return None

# Main Function to display the menu and controls to the user
def main():
   print("Wilhug8130 Spreadsheet Automation Menu")

   filePath = "ZooData.csv"
   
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

      if userChoice == "1":
         dataType = chooseDataType()
         if dataType is None:
            return
         getInput(filePath, dataType)
      elif userChoice == "2":
         viewData(filePath)
      elif userChoice == "3":
         print("Functionality not implemented currently")
   else:
      print("Error: Invalid choice selected")


main()
