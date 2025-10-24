# You are given a list of daily weather data, where each element is a dictionary containing a date and a temperature reading.

weather_data = [ {"date": "2025-10-10", "temperature": 35.2}, {"date": "2025-10-11", "temperature": 36.5}, {"date": "2025-10-12", "temperature": 37.1}, {"date": "2025-10-13", "temperature": 28.0}, {"date": "2025-10-14", "temperature": 29.3}, {"date": "2025-10-15", "temperature": 36.9}, {"date": "2025-10-16", "temperature": 37.8}, {"date": "2025-10-17", "temperature": 38.6}, {"date": "2025-10-18", "temperature": 39.9}, {"date": "2025-10-19", "temperature": 40.2}, ]

# for i in range(1,len(weather_data)):
#     pass

# temp = [weather['temperature'] for weather in weather_data if weather["temperature"]>30]
# print(temp)

# consecutive = []
# current = [temp[0]]
# for i in range(1,len(temp)):
#     if temp[i] == temp[i-1]+1:
#         current.append(temp[i])
#     else:
#         consecutive.append(current)
#         current = [temp[i]]
# consecutive.append(current)   
# print(consecutive)    
# for group in consecutive:
#     print(group)
# count = 0
# start_date = None
# for day in weather_data:
#     if day['temperature']>30:
#         if count == 0:
#             start_date = day['date']
#         count+=1
#         end_date = day['date']      

# print(start_date)
# print(end_date)

streaks = [] 
count = 0
start_date = ""

for i in range(len(weather_data)):
    if weather_data[i]["temperature"] > 30:
        if count == 0:
            start_date = weather_data[i]["date"] 
        count += 1
        end_date = weather_data[i]["date"] 
    else:
        if count > 0:
            streaks.append({ "count": count,"start": start_date, "end": end_date})
            count = 0

if count > 0:
    streaks.append({ "count": count,"start": start_date, "end": end_date})

longstreak = streaks[0]
for streak in streaks:
    if streak["count"] > longstreak["count"]:
        longstreak = streak

print(streaks)
print("Longest hot streak",longstreak)