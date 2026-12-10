import pandas as pd
import pyodbc
import snowflake.connector as snow

def read_db_sql_server(database_type,query):
    creds = pd.read_excel("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\test_automation_framework\\config\\creds_file.xlsx")
    creds = creds.query(f"database_type == '{database_type}' ")

    username =  creds.at[0,"username"]
    password = creds.at[0,"password"]
    host = creds.at[0,"host"]
    databasename = creds.at[0,"databasename"]


    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={host};"
        f"DATABASE={databasename};"
        f"UID={username};"
        f"PWD={password};"
    )
    print("query", query)
    df = pd.read_sql(query,con=conn)


    return df


def read_db_snowflake(database_type,query):
    creds = pd.read_excel(
        "C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\test_automation_framework\\config\\creds_file.xlsx")
    print(creds)
    creds = creds.query(f"database_type == '{database_type}' ")
    print(creds)

    username = creds.at[4, "username"]
    password = creds.at[4, "password"]
    host = creds.at[4, "host"]


    conn = snow.connect(
        user=username, #'seenuk8',
        password= password, #'Dharmavaram@2026',
        account=host, # 'hvmochp-da30562',
        warehouse='COMPUTE_WH',
    )

    df = pd.read_sql(sql=f'select * from test_db.test_schema.policy', con=conn)

    print(df)
    return df

