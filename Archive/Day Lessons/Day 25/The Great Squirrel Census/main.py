import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

count = data.value_counts("Primary Fur Color")
count.to_csv("squirrel_count.csv")
print(count)