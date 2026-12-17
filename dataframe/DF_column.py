import pandas as pd

student = {"Name":["Upali","Suryansh","Parth","Raghav","Rikisha","Rashmi"],"Age":[19,19,19,19,20,20]}
df = pd.DataFrame(student, index=["s1","s2","s3","s4","s5","s6"])

#add new columns
df["GPA"]=[8.7,8.1,7.9,7.6,7.6,7.4]
print(df)

#add new row
new_row=pd.DataFrame([{"Name":"Sandy","Age":21,"GPA":7.8},{"Name":"Aditi","Age":20,"GPA":8.3}],index=["s7","s8"])
df = pd.concat([df, new_row])
print(df)