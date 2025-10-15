import os
from dotenv import load_dotenv

# Load the environment variables
load_dotenv()

# Print them to check
print("MONGO_URI:", os.getenv("MONGO_URI"))
print("DB_NAME:", os.getenv("DB_NAME"))
print("COLLECTION_NAME:", os.getenv("COLLECTION_NAME"))
