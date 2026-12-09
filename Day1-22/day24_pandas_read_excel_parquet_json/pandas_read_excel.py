import pandas as pd
from streamlit.elements.widgets import data_editor

pd.set_option("display.max_columns", 100)
pd.set_option("display.width", 500)

df = pd.read_excel(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\input_files\Contact_info.xlsx",
                   header = 0, sheet_name = 0, nrows = 10)

print(df)
# print(type(df))
#
# print(type(df['customer']))

# print(df[['Identifier','Surname']])
# print(df[0])
#
# print(df['product'])
#


# {0: sheet data
# 1 : sheetdata}