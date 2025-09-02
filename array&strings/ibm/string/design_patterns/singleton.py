# The Singleton is a creational design pattern that ensures:

# Only one instance of a class exists throughout the application.

# There’s a global point of access to that instance.

# Why Use It?
# When exactly one object should coordinate actions across the system.

# Avoids multiple copies that could lead to inconsistent states.

# Saves resources if the object is expensive to create.

# Common Use Cases
# Database connection managers

# Configuration managers

# Logging services

# Caches

# Thread pools
#one database connection

import sqlite3

class DatabaseConnection:
    _instance=None
    def __new__(cls,db_file):
        if cls._instance is None:
            print("Creating new Database Connection",db_file)
            cls._instance = super(DatabaseConnection,cls).__new__(cls)
            cls._instance.connection = sqlite3.connect(db_file)
        return cls._instance
    
    def get_connection(self):
        return self.connection

db1 = DatabaseConnection("app.db")  
db2 = DatabaseConnection("base.db") 
print(db1)
print(db2)

print(db1 == db2)
