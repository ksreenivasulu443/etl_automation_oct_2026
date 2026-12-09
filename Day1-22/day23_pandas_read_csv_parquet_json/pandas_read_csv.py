import pandas as pd

# df_csv1= pd.read_csv(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_header.csv", header=0)
# #
# df_csv2 = pd.read_csv("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\day23_pandas_read_csv_parquet_json\\customer_with_header.csv")
# #
#
# df_csv3 = pd.read_csv("C:/Users/Haritha/PycharmProjects/etl_automation_oct_2026/day23_pandas_read_csv_parquet_json/customer_with_header.csv")

# df_csv4 = pd.read_csv("C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_header.csv")

# df_csv1= pd.read_csv(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_header.csv",
#                      header=0, sep=',', nrows=2)
# print(df_csv1)
# print(df_csv2)
# print(df_csv3)
#
# df_without_header= pd.read_csv(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_out_header.csv",
#                      header=None,
#                      names=['CustomerId','CustName','Email','City','Phoneno'] )
#
# print(df_without_header)
# print(df_without_header.columns)
#
# df_csv1= pd.read_csv(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_header.csv",
#                      header=0,
#                      sep=',',
#                      names=['sno','CustName','Email','City','mobile'])
#
# print(df_csv1)

#
df = pd.read_csv(filepath_or_buffer=r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_with_two_header.csv",
                 #header=2,
                 skiprows=2,
                 sep=',',
                 skipfooter=3,engine='python'
                )
#
# print(df)
#
# df = pd.read_csv(r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_tab_sep.csv",
#                  sep='\t',
#                  header=0)
#
# print(df)

df_fix = pd.read_fwf(filepath_or_buffer=r"C:\Users\Haritha\PycharmProjects\etl_automation_oct_2026\day23_pandas_read_csv_parquet_json\customer_fixed_width.csv",
                     widths=[5,20,15,10], header=None, names=['sno','name', 'city','country'], dtype={'sno':int,'name':str,'city':str,'country':str})

print(df_fix)

print(df_fix.dtypes)





