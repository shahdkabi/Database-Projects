import os
from pymongo import MongoClient
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class MongoDBHelper:
    """A helper class to manage MongoDB operations using OOP principles."""

    def __init__(self, db_name: str, collection_name: str):
        """Initialize the MongoDB connection using environment variables."""
        uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        self.collection = self.db[collection_name]
        print(f"Connected to database: {db_name}, collection: {collection_name}")

    # ---------------------- INSERT OPERATIONS ----------------------

    def insert_one(self, document: dict):
        result = self.collection.insert_one(document)
        print(f"Inserted one document with ID: {result.inserted_id}")
        return result.inserted_id

    def insert_many(self, documents: list):
        result = self.collection.insert_many(documents)
        print(f"Inserted {len(result.inserted_ids)} documents.")
        return result.inserted_ids

    # ---------------------- READ OPERATIONS ----------------------

    def find_all(self):
        return list(self.collection.find())

    def find_by_filter(self, filter_query: dict):
        return list(self.collection.find(filter_query))

    def find_by_field_greater_than(self, field: str, value):
        query = {field: {"$gt": value}}
        return list(self.collection.find(query))

    # ---------------------- UPDATE OPERATIONS ----------------------

    def update_one(self, filter_query: dict, update_values: dict):
        result = self.collection.update_one(filter_query, {"$set": update_values})
        print(f"Modified {result.modified_count} document(s).")
        return result.modified_count

    def update_many(self, filter_query: dict, update_action: dict):
        result = self.collection.update_many(filter_query, update_action)
        print(f"Modified {result.modified_count} document(s).")
        return result.modified_count


# ---------------------- USAGE EXAMPLE ----------------------

if __name__ == "__main__":
    # Load DB name and collection from environment
    db_name = os.getenv("DB_NAME", "schoolDB")
    collection_name = os.getenv("COLLECTION_NAME", "students3py")

    db_helper = MongoDBHelper(db_name, collection_name)

    # Insert a single student
    student = {
        "name": "Li Wei",
        "age": 21,
        "major": "AI Engineering",
        "gpa": 3.9,
        "city": "Beijing",
        "skills": ["Python", "TensorFlow", "Data Analysis"]
    }
    db_helper.insert_one(student)

    # Insert multiple Chinese students
    many_students = [
        {"name": "Chen Ming", "age": 22, "major": "Cyber Security", "gpa": 3.6, "city": "Shanghai", "skills": ["Networking", "Linux", "PenTesting"]},
        {"name": "Zhang Li", "age": 23, "major": "Data Science", "gpa": 3.8, "city": "Shenzhen", "skills": ["Python", "Pandas", "Statistics"]},
        {"name": "Wang Fang", "age": 20, "major": "Software Engineering", "gpa": 3.7, "city": "Guangzhou", "skills": ["Java", "C++", "OOP"]},
        {"name": "Liu Yan", "age": 24, "major": "Cloud Computing", "gpa": 3.5, "city": "Chengdu", "skills": ["AWS", "Docker", "Kubernetes"]},
        {"name": "Sun Hao", "age": 22, "major": "Robotics", "gpa": 3.9, "city": "Beijing", "skills": ["Python", "ROS", "Machine Learning"]},
    ]

    db_helper.insert_many(many_students)

    # Print all students to verify
    print("\nAll students in the database:")
    for s in db_helper.find_all():
        print(s)
