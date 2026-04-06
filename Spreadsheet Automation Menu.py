# Spreadsheet Automation Menu Project
# Week 5 Graphing Data
# Author: Will Hughes

from datetime import datetime
from openpyxl import Workbook
from openpyxl.chart import BarChart, LineChart, Reference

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

# Create Chart Function
# Arguments:
#    filePath (str) - path to the CSV data file
#    chartType (str) - type of chart to create
# Return Value:
#    None
def createChart(filePath,chartType):
   try:
      print("Which type of data would you like to graph?")
      print("1: Initial data")
      print("2: Converted Data")
      sourceChoice = input("Enter 1 or 2: ")

      dataRows = []

      with open(filePath, "r") as dataFile:
         for line in dataFile:
            line = line.strip()
            
            if line != "":
               parts = line.split(",")

               if len(parts) >= 3:
                  dateValue = parts[0].strip()
                  originalValue = float(parts[1].strip())
                  convertedValue = float(parts[2].strip())
                  dataRows.append([dateValue, originalValue, convertedValue])
      if len(dataRows) == 0:
         print("No data found in the CSV file.")
         return

      workbook = Workbook()
      worksheet = workbook.active
      worksheet.title = "Report"

      worksheet["A1"] = "Date"
      worksheet["B1"] = "Initial Value"
      worksheet["C1"] = "Converted Value"

      rowNum = 2
      for row in dataRows:
         worksheet.cell(row=rowNum, column=1, value=row[0])
         worksheet.cell(row=rowNum, column=2, value=row[1])
         worksheet.cell(row=rowNum, column=3, value=row[2])
         rowNum += 1

      if sourceChoice == "1":
         valueCol = 2
      else:
         valueCol = 3

      values = Reference(worksheet, min_col=valueCol, min_row=1, max_row=len(dataRows) + 1)
      labels = Reference(worksheet, min_col=1, min_row=2, max_row=len(dataRows) + 1)

      if chartType == "bar":
         chart = BarChart()
      else:
         chart = LineChart()

      chart.add_data(values, titles_from_data=True)
      chart.set_categories(labels)

      dataType = chooseDataTypeName()

      if dataType == "1":
         if sourceChoice == "1":
            chart.y_axis.title = "Temperature (Fahrenheit)"
         else:
            chart.y_axis.title = "Temperature (Celcius)"
      elif dataType == "2":
         if sourceChoice == "1":
            chart.y_axis.title = "Weight (Pounds)"
         else:
            chart.y_axis.title = "Weight (Kilograms)"
      elif dataType == "3":
         if sourceChoice == "1":
            chart.y_axis.title = "Rainfall (Inches)"
         else:
            chart.y_axis.title = "Rainfall (Centimeters)"

      chart.x_axis.title = "Date"
      chart.title = "wilhug8130 " + datetime.now().strftime("%m/%d/%Y")

      worksheet.add_chart(chart, "E2")

      workbook.save("final.xlsx")
      print("Chart report saved as final.xlsx")

   except Exception as e:
      print("Error creating chart:", e)

# Generate Report Function
# Arguments:
#    filePath(str) - path to the CSV data file
# Return Value:
#    None
def generateReport(filePath):
   print("Which graph type would you like to create?")
   print("1: Bar Chart")
   print("2: Line Chart")
   graphChoice = input("Enter 1 or 2: ")

   if graphChoice == "1":
      createChart(filePath, "bar")
   elif graphChoice == "2":
      createChart(filePath, "line")
   else:
      print("Invalid graph type selected.")

# Helper Function for Chart Labels
def chooseDataTypeName():
   print("Select the data type stored in the CSV file:")
   print("1: Temperature (F to C)")
   print("2: Weight (lbs to kilos)")
   print("3: Rainfall Amount (in to cm)")
   return input("Enter 1, 2, or 3: ")
   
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

   while True:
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
            generateReport(filePath)
         elif userChoice == "4":
            print("Exiting program ... Goodbye!")
            break
      else:
         print("Error: Invalid choice selected")


main()
