from dotenv import load_dotenv

import pymssql
import os 

load_dotenv()

conn = pymssql.connect(
    server="localhost",
    port=1433,
    user=os.getenv("MS_SQL_USER"),
    password=os.getenv("MS_SQL_PASSWORD"),
    database="master", 
    autocommit=True,     
)
cursor = conn.cursor()
cursor.execute("CREATE DATABASE Rainbow;")
conn.close()
print("Database created.")