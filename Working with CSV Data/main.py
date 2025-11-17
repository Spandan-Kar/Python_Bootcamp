# with open("weather_data.csv") as data_file:
#     data= data_file.readlines()
#     print(data)

# import csv
#
# with open("weather_data.csv") as data_file:
#     temperatures = []
#     data= csv.reader(data_file)
#     for row in data:
#         if row[1] != "Temp":
#             temperatures.append(int(row[1]))
#
#     print(temperatures)

import pandas

data = pandas.read_csv("weather_data.csv")
print(type(data))

# print(data)
#
# print(data["Temp"])
print(type(data["Temp"]))

data_dict= data.to_dict()
print(data_dict)

temp_list= data["Temp"].to_list()
print(temp_list)
print(len(temp_list))

average= sum(temp_list)/len(temp_list)
print(average)
print(data["Temp"].mean())

print(data["Temp"].max())
print(data["Temp"].min())

#Print data in columns
print(data["Condition"])
print(data.Condition)

#Get data in row
print(data[data.Day == "Monday"])

#Check condition to extract data
print(data[data.Temp == data.Temp.max()])

#More ways to manipulate data
monday= data[data.Day == "Monday"]
print(monday.Condition)

#Challenge: Convert monday's temperature to fahrehheit

monday= data[data.Day == "Monday"]
monday_temp= monday.Temp[0]
monday_temp_F= monday_temp * 9/5 + 32
print(monday_temp_F)

data_dictionary = {
    "students": ["Spandan","Gyeomi","Sanemi"],
    "marks": [640, 653, 500]
}

hashira= pandas.DataFrame(data_dictionary)
hashira.to_csv("new_data.csv")