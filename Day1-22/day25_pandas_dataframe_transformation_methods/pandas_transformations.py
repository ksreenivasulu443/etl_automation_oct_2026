import pandas as pd
from ydata_profiling import ProfileReport



pd.set_option('display.max_columns',None)
pd.set_option('display.width',2000)
# d = {'col1': [1, 2], 'col2': [3, 4]}
# df = pd.DataFrame(data=d)

df = pd.read_parquet("C:\\Users\\Haritha\\PycharmProjects\\etl_automation_oct_2026\\input_files\\userdata1.parquet")

print(df)

print("Number of rows and columns in df")

print(df.shape, type(df.shape))

print("number of rows", df.shape[0])
print("number of columns", df.shape[1])
print("number rows using len", len(df))

print("dataframe summary")
print(df.dtypes)
print(df.describe())

# profile = ProfileReport(
#     df,
#     title="Customer Data Profiling Report",
#     explorative=True
# )
#
# # Export report to HTML
# profile.to_file("customer_profiling_report.html")
