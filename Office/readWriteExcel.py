import openpyxl

# Add exist Excel file
worksheets = openpyxl.load_workbook("excelDemo.xlsx")

# Select sheet
sheet = worksheets.active

# Read the value of cell
cell_value = sheet['A1'].value
print(f"The value of cell A1: {cell_value}")

# Modify the value of cell
sheet['A1'] = "ABC"

# Save file
worksheets.save("saveAsExcelDemo.xlsx")