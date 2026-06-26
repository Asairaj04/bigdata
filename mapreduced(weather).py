import pandas as pd

# Read weather dataset
data = pd.read_csv("weather(3).csv")

# MAP PHASE
print("MAP OUTPUT")
mapped_data = []

for index, row in data.iterrows():
    city = row["City"]
    temp = row["Temperature"]

    mapped_data.append((city, temp))
    print((city, temp))

# REDUCE PHASE
print("\nREDUCE OUTPUT")

city_temp = {}

for city, temp in mapped_data:

    if city not in city_temp:
        city_temp[city] = []

    city_temp[city].append(temp)

# Calculate average temperature
for city in city_temp:

    avg_temp = sum(city_temp[city]) / len(city_temp[city])

    print(city, "Average Temperature =", avg_temp)
