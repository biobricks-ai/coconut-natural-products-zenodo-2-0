import pandas as pd
import os

df = pd.read_parquet("brick/data.parquet")
print("Columns:", list(df.columns))
print("Sample:", df.head(1).to_dict())
