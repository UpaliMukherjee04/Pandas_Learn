import pandas as pd

#aggregate functions= reduces a set of values into a single summary value used to summarize and analyse data often used with groupby() function

df=pd.read_csv("categories.csv")
print(df)

#whole dataframe
print(df.mean(numeric_only=True)) #mean of numeric columns
print(df.sum(numeric_only=True))
print(df.min(numeric_only=True))
print(df.max(numeric_only=True))
print(df.count())


