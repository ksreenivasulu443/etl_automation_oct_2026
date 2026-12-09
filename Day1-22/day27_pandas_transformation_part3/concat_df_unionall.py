import pandas as pd
import numpy as np

customers1 = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 109],
    "region": ["South", "North", np.nan, "West", "East", np.nan],

})

customers2 = pd.DataFrame({
    "customer_id": [101, 102, 103, 104, 105, 109,110],
    "region": ["South", "North", np.nan, "west", "East", np.nan,'East'],

})

print(customers1)
print(customers2)
# print("unionall/concat")
# print(pd.concat([customers1, customers2], axis=1))

# file1
# file2

print(customers1.compare(customers2))
