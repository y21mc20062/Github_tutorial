import pandas as pd
from pathlib import Path
from datetime import datetime

df_csv = pd.read_csv(r"D:\DE\data\customers-100.csv")
#print(df_csv)
timestamp = datetime.today().strftime("%Y%m%d")

output_path = Path(r"D:\DE\data")/f"sales_{timestamp}.csv"
output_path.parent.mkdir(parents = True,exist_ok = True)
df_csv.to_csv(output_path,index=False,encoding = "utf-8")

print(f"Saved: {output_path}")