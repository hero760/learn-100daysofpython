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

print(data)