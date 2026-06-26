from pymongo import MongoClient
import pandas as pd

client = MongoClient("mongodb://localhost:27017/")
db = client["BigDataDB"]
collection = db["StudentData"]

df = pd.read_csv("students.csv")

print("\nOriginal CSV Data:\n")
print(df)

data = df.to_dict(orient="records")

collection.delete_many({})

collection.insert_many(data)

print("\nCSV Data Inserted into MongoDB Successfully\n")

records = list(collection.find())

mongo_df = pd.DataFrame(records)

mongo_df = mongo_df.drop(columns=["_id"])

print("Data Read From MongoDB:\n")
print(mongo_df)
mongo_df["Marks"] = mongo_df["Marks"] + 5
filtered = mongo_df[mongo_df["Marks"] > 85]
sorted_data = filtered.sort_values(by="Marks", ascending=False)
print("\nManipulated Data:\n")
print(sorted_data)

for index, row in sorted_data.iterrows():
    collection.update_one(
        {"Name": row["Name"]},
        {"$set": {"Marks": int(row["Marks"])}}
    )

print("\nMongoDB Updated Successfully\n")

print("Final Data From MongoDB:\n")

for record in collection.find({}, {"_id": 0}):
    print(record)
