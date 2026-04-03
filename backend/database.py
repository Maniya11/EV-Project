from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["ev_charging"]
stations_col = db["stations"]
bookings_col = db["bookings"]