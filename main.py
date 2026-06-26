import sqlite3
database="database.sqlite"
conn=sqlite3.connect(database)
print("database connected successfully.")

import pandas as pd
querry="SELECT * FROM sqlite_master WHERE type='table'"
table=pd.read_sql(querry,conn)
print(table)

print("---------------------------------------------------")

querry2="SELECT * FROM TEAM"
table2=pd.read_sql(querry2,conn)
print(table2)   

print("---------------------------------------------------")

querry3="SELECT * FROM MATCH"
table3=pd.read_sql(querry3,conn)
print(table3)