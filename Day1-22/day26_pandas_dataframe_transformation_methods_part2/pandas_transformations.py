import pandas as pd
from pandasql import sqldf


pd.set_option('display.max_columns',None)
pd.set_option('display.width',2000)
pd.set_option('display.max_rows',10)
# d = {'col1': [1, 2], 'col2': [3, 4]}
# df = pd.DataFrame(data=d)

df = pd.read_parquet("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\input_files\\userdata1.parquet")

print(df)

# print("Number of rows and columns in df")

# print(df.shape, type(df.shape))
#
# print("number of rows", df.shape[0])
# print("number of columns", df.shape[1])
# print("number rows using len", len(df))
#
# print("dataframe summary")
# print(df.dtypes)
# print(df.describe())
#########################################################################################
#Columns and row selection
#########################################################################################

# select col1, col2, col3, ... from table

# print(sqldf(""" select registration_dttm,
#                     upper(first_name) as first_name,
#                     lower(last_name) as last_name,
#                     upper(email)  as email from df """))

# print(df.columns)
# print("="*100)
# print("selecting firstname column")
# print(df.first_name) # if we have spaces in the column, this syntax will not work
# print(df['first_name'])
# print(type(df.first_name))
# print(len(df.first_name))
# # print(df.last_name)
# print("="*100)

# d = {'col 1': [1, 2], 'col2': [3, 4]}
# df = pd.DataFrame(data=d)
# # print(df.col 1)
# print(df['col 1'])
# print(df.columns)
# print("="*100)
# print("selecting multiple column")
# print(df[['id','email','gender']])
# print("="*100)
#===========================================================================================
#row selection
#===========================================================================================
# print(df[['first_name','last_name','email','gender']].query("gender == 'Male'"))
# print("="*100)
#
# df.query("gender == 'Male'").to_csv('test.csv')
# print(df.columns)
# print(df.iloc[0:5])
#
# print(df.iloc[10:15, 10:12]) # iloc[row filter , column filter]

# print(df.loc[0:10, 'country':'title']) # loc function will not exclude end value

# print(df.iat[1,2])

print(df.sample(n= 5, random_state=100001))#random_state will generate static o/p everytime until we change


print(df.sample(frac= 0.25, random_state=100002))#random_state will generate static o/p everytime until we change

# 1 [101,105,107,109,110,809] 6
# 2 [201,119,900,890,203] 5
# 3 [301,419,700,90,3]










