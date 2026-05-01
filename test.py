import pyodbc

try:
    con = pyodbc.connect("DSN=FoodDB;UID=root;PWD=system")
    print("Connected successfully!")
except Exception as e:
    print("Error:", e)