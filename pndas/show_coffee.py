import pandas as pd

path = r"C:\Users\user\pandas\complete-pandas-tutorial\warmup-data\coffee.csv"

df = pd.read_csv(path)
print(df.head())
