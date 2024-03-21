# data = []
# with open("weather_data.csv") as weather:
#     weather_list = weather.readlines()
#
# for line in weather_list:
#     line_stripped = line.strip()
#     data.append(line_stripped)
#
# print(data)


import csv

with open("weather_data.csv") as data_file:
    data = csv.reader(data_file)
    temperatures = []
    csv.
    for row in data:
        print(row)
