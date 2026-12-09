import pandas as pd
import pyodbc
pd.set_option("display.max_columns", 100)
pd.set_option("display.width", 500)
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 18 for SQL Server};"
    "SERVER=retaildbadmin.database.windows.net;"
    "DATABASE=free-sql-db-0509373;"
    "UID=octadmin;"
    "PWD=Dharmavaram1@;"
)

source = pd.read_excel(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\input_files\Contact_info.xlsx",
                   header = 0, sheet_name = 0, nrows = 10)

target = pd.read_sql("SELECT  * FROM [dbo].[EMP] e inner join [dbo].[dept] d on e.dept_id=d.dept_id", conn)

from pandasql import sqldf

# sqldf("select * from source except select * from target")

# source.compare(target)


# ETL: csv input ( table) csv
# target : database (table) csv


#
# import pandas as pd
# import snowflake.connector as snow
#
# pd.set_option('display.max_columns',None)
# pd.set_option('display.width',2000)
#
#
# conn=snow.connect(
#     user='fedexadmin',
#     password='Dharmavaram1@1@',
#     account='kefeety-io28450',
#     warehouse='COMPUTE_WH',
# )
#
# df = pd.read_sql(sql="select * from test_db.test_schema.customer", con= conn)
#
# print(df)