Step 6 — MongoDB setup and data ingestion into the database

Install required dependencies
Open the terminal inside your project root:
uv add pymongo python-dotenv


Library	Purpose
pymongo	Connect Python applications to MongoDB
python-dotenv	Load environment variables from .env
pandas	Read and process CSV files — already installed


".env",
".env.example",
"src/mlops_practise/configuration/mongodb_connection.py",
"scripts/upload_data.py",
"notes/step6.md", 
these are required files created 


6.2 — Set up MongoDB Atlas
Visit MongoDB Atlas.

Complete the following:
1. Create an account or sign in.
2. Create a new project named mlops-practise.
3. Create a free cluster if available.
4. Create a database user with a strong password.
5. Configure network access using your current IP address.
6. Select Connect → Drivers → Python. (where we can get the string)
7. Copy the MongoDB connection string.


connection sting -> mongodb+srv://sigebhanuprakash171_db_user:<db_password>@cluster0.scoc7ox.mongodb.net/

Why do we need both files?
Feature	.env	.env.example
Contains real credentials	Yes	No
Push to GitHub	No	Yes
Used by application	Yes	No
Helps new developers configure the project	No	Yes
When a new engineer joins the company, they can inspect .env.example to understand which environment variables are required without accessing our credentials.

Define database constants 
src/mlops_practise/constants/__init__.py
DATABASE_NAME = "scania"

COLLECTION_NAME = "sensor_data"

MONGODB_URL_KEY = "MONGODB_URL"

TARGET_COLUMN = "class"
Why use constants?
Instead of repeatedly writing database names and collection names throughout our application, we define them in one central location.

Later, we can import them:
from mlops_practise.constants import DATABASE_NAME

Write the MongoDB connection file
Open:
src/mlops_practise/configuration/mongodb_connection.py