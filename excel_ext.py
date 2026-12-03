import pandas as pd

path = "student.xlsx"

# Read Excel file
df = pd.read_excel(path)

print(df)

# Read all sheets
sheets = pd.read_excel(path, sheet_name=None)

# Print sheet names
print(sheets.keys())