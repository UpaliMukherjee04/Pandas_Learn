import pandas as pd

df=pd.read_csv("nominations.csv",index_col="performing_artists")

artist=input("Enter name of artist")

#non-existent name gives key error so use exception handling
try:
    print(df.loc[artist,["nominee_order","work_title"]].to_string())
except:
    print(f"{artist} not found or some error occured")
finally:
    print("Thank you!")