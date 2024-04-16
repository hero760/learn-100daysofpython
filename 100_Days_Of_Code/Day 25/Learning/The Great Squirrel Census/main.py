import pandas

data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")

unique_values = data.value_counts(["Primary Fur Color"])
unique_values.to_csv("squirrel_count.csv")
print(unique_values)
