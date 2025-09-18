import pandas as pd

# Read excel file
data = pd.read_excel("excelDemo.xlsx")

# Show 5 lines data in the front
print(data.head())  # The default of parameter of head() is 5


