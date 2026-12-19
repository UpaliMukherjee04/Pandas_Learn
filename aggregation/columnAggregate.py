import pandas as pd
df=pd.read_csv("categories.csv")

#only columns
print("Mean of nominations:",df["nominations"].mean())
print("Sum of nominations:",df["nominations"].sum())
#min()
#max()
#count()
