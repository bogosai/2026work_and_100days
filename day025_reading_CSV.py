import os
import csv
import pandas as pd
import statistics as stat

os.system("cls")
# print(os.getcwd())
# csvl = []
# with open("./csv/weather_data.csv", mode="r", encoding = "UTF-8") as csvf:
#     csvd = csv.reader(csvf)
#     ind = 0
#     temperatures = []
#     for _ in csvd:
#         if ind > 0:
#             temperatures.append(int(_[1]))
#         ind += 1

# datafr = pandas.read_csv("./csv/weather_data.csv")
# print(datafr["temp"].mean())
# print(datafr["temp"].max())

# print(datafr[datafr["temp"] == datafr["temp"].max()])

# print(datafr[datafr["day"] == "Monday"])

# monday = datafr[datafr["day"] == "Monday"]
# print(monday["temp"] * 9/5 + 32)



data_frame = pd.read_csv('./csv/2018_Central_Park_Squirrel_Census_-_Squirrel_Data_20260110.csv')
# data_frame_series = data_frame["Highlight Fur Color"]

data_frame_count = data_frame.groupby('Highlight Fur Color').size().reset_index(name="nb")
print(data_frame_count)
# data_frame_filtered = data_frame[data_frame["Highlight Fur Color"] == "Gray"]
data_frame_count.to_csv("squi_groupby_color.csv", index_label="Row_number")
