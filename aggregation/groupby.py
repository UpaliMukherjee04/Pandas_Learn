import pandas as pd
df=pd.read_csv("categories.csv")

group = df.groupby("first_year")

#apply aggregrate function after grouping rows columnwise
print(group["winning_nominations"].mean())
print(group["winning_nominations"].sum())