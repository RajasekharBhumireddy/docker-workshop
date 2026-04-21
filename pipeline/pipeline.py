import sys

import pandas as pd
print('arguments:', sys.argv)

month = int(sys.argv[1])

df = pd.DataFrame({'day': [1, 2, 3], 'num_passengers': [4, 5, 6]})
df['month'] = month
df.to_parquet(f'output_{month}.parquet')

print(df)
print(f'Hello from pipeline.py!, month={month}')