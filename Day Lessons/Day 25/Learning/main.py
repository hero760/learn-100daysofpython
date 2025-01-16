# import pandas
#
# data = open("weather_data.csv", "r")
# print(data.readlines())
# #
# import csv
#
# with open("weather_data.csv") as data_files:
#     data = csv.reader(data_files)
#     temperatures = []
#     for row in data:
#         temperatures.append(row[1])
#         print(temperatures)

import pandas

data = pandas.read_csv("weather_data.csv")

# data_list = data["temp"].to_list()
# data_max = data["temp"].max()
# print(data_max)
#
# data_highest_temp = data.temp.max()
# print(data[data.temp == data_highest_temp])

monday = data[data.day == "Monday"]
print(monday.temp * (9/5) + 32)