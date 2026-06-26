from pymongo import MongoClient
import pandas as pd


# Connect MongoDB

client = MongoClient(
    "mongodb://localhost:27017/"
)


db = client["bigdata"]

collection = db["titanic"]



# Count total records

count = collection.count_documents({})

print("Total Passengers:", count)



# Display first 5 records

print("\nFirst 5 Records")

for data in collection.find().limit(5):
    print(data)



# Find survived passengers

print("\nSurvived Passengers")

survived = collection.find(
    {
        "Survived":1
    }
)


for passenger in survived.limit(10):
    print(passenger["Name"])



# Average age

pipeline = [
{
"$group":
{
"_id":None,
"average_age":
{
"$avg":"$Age"
}
}
}
]


result = collection.aggregate(pipeline)


for r in result:
    print(
    "\nAverage Age:",
    r["average_age"]
    )