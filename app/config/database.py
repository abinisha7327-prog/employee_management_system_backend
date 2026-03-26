import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client=MongoClient("mongodb+srv://abinisha7327_db_user:hWPtij8HTdlIANrG@cluster0.fmpqdf9.mongodb.net/?appName=Cluster0")
db = client["abinisha7327_db_user"]

users_collection = db["users"]
employee_collection = db["employees"]
prediction_collection = db["predictions"]
collection = db["employees"]
performance_collection = db["performance"]
attendance_collection = db["attendance"]
hr_collection = db["hr"]