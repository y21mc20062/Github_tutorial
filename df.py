import docs_read
import pandas as pd

raw_df = docs_read.df_csv
df = pd.DataFrame(raw_df)

print(df.loc[[0,1]])