import pandas as pd
from test_automation_framework.utility.read_db_library import read_db_sql_server, read_db_snowflake
from test_automation_framework.utility.read_file_library import read_file
from test_automation_framework.utility.validation_library import count_validation, duplicate_validation, null_check, unique_validation, schema_check, data_compare

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

test_cases = pd.read_excel("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\test_automation_framework\\config\\test_cases.xlsx")


print("Execution indicator = Y records")
test_cases_e = test_cases.query(" execution_ind == 'Y' ")


for index, row in test_cases_e.iterrows():

    if row['source_type'] == 'SQLSERVER':
        source = read_db_sql_server(database_type= row['source_database_type'],query = row['source_query'])
    elif row['source_type'] == 'SNOWFLAKE':
        source = read_db_snowflake(database_type= row['source_database_type'],query = row['source_query'])
    else:
        source = read_file(file_path = row['source_path'] ,
                           file_type = row['source_type'],
                           user_sep = row['file_separator'],
                           user_header = int(row['file_header'])
                           )

    if  row['target_type'] == 'SQLSERVER':
        target = read_db_sql_server(database_type=row['target_database_type'], query=row['target_query'])
    elif row['target_type'] == 'SNOWFLAKE':
        target = read_db_snowflake(database_type= row['target_database_type'],query = row['target_query'])
    else:
        target = read_file(file_path=row['target_path'],
                           file_type=row['target_type'],
                           user_sep=row['file_separator'],
                           user_header=int(row['file_header'])
                           )

    print("="*100)
    print(source)
    print("="*100)
    print(target)

    print( row['validations'].split(','))

    for validation in row['validations'].split(','):
        if validation =='count':
            count_validation(source_df=source,target_df=target)
        elif validation =='duplicate':
            duplicate_validation(df=target,primary_keys=row['primary_key'])
        elif validation =='unique':
            unique_validation(df=target, unique_columns=row['unique_columns'])
        elif validation =='null':
            null_check(df=target,not_null_columns=row['not_null_columns'])
        elif validation =='schema':
            schema_check(source,target)
        elif validation =='data_compare':
            data_compare(source,target)

