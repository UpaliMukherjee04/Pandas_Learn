import pandas as pd

df = pd.read_csv("nominations.csv",index_col="performing_artists") #sets as the label

#selection by column

print(df[["category","work_title"]]) #use to_string() to print all rows for that column

#selection by rows--each row has a label from 0 by default

print(df)
print(df.loc["Van Cliburn"]) #row having this performing artist
print(df.loc["Van Cliburn",["result","nominee_order"]]) #columns for row with the given label
print(df.iloc[1]) #2nd row
print(df.iloc[0:11:2,0:4].to_string()) #start-stop-step like arrays(rows,columns)


