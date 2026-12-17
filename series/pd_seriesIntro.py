import pandas as pd

#series-- A 1D labelled array that can hold any datatype

data = [10.00,20.7,30,40]   #any string in the list makes the datatype as "object"
series=pd.Series(data)
print(series)    #prints a table with an index along with each element and metadata about the series(datatype)

#custom index
fruits=["apple","mango","banana"]
fruitSeries=pd.Series(fruits,index=["a","b","c"])
print(fruitSeries)


print(fruitSeries.loc["b"])  #returns value at label mentioned and key error when lable doesnt exist
print(fruitSeries.iloc[0])  #fruit at integer index (like array index)
print(series[series>=20]) #filtering

