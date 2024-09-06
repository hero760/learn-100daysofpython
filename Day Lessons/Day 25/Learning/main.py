# data = []
# with open("weather_data.csv") as weather:
#     weather_list = weather.readlines()
#
# for line in weather_list:
#     line_stripped = line.strip()
#     data.append(line_stripped)
#
# print(data)


# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     for row in data:
#         if row[1] != "temp":
#             temperatures.append(int(row[1]))
#     print(temperatures)

import pandas

data = pandas.read_csv("weather_data.csv")
# temp_list = data["temp"].to_list()
# temp_list_length = len(temp_list)
# temp_list_total = 0
# for number in temp_list:
#     temp_list_total += number
# # temp_list_average = temp_list_total / temp_list_length
#
# max_temp = data["temp"].max()
# print(max_temp)
# print(data[data["temp"] == max_temp])
# print(data[data["day"] == "Monday"])

# monday = data[data.day == "Monday"]
# f_temp = (monday.temp * 9/5) + 32
# print(f_temp)

