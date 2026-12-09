import pandas as pd
pd.set_option("display.max_columns", 100)
pd.set_option("display.width", 500)
df = pd.read_parquet("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\input_files\\userdata1.parquet")

print(df)

# sno : 101, 102, 103, 104
# name : A,B, C, D,
# columns : sno, name
# meta data

# Databricks ( delta table)
#
# parquet --> table

