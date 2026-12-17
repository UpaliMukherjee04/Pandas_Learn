import pandas as pd

#DataFrame= 2D tabular data like an excel sheet

student = {"Name":["Upali","Suryansh","Parth","Raghav","Rikisha","Rashmi"],"Age":[19,19,19,19,20,20]}
df = pd.DataFrame(student, index=["s1","s2","s3","s4","s5","s6"])

print(df)  #prints name and age of each student as separate columns along with an index value starting from 0(when index not specified)

print(df.loc["s3"]) #all details of label s3 (name, age, label, datatype)
print(df.iloc[1]) #index based search


