import sqlite3

conn = sqlite3.connect("jarvis.db")
cursor = conn.cursor()
query = "CREATE TABLE IF NOT EXISTS sys_command(id integer primary key, name VARCHAR(100), path VARCHAR(1000))"
cursor.execute(query)
#query = "INSERT INTO sys_command VALUES (null,'EXCEL', 'C:\\Program Files\\Microsoft Office\\root\\Office16\\EXCEL.EXE')"
#cursor.execute(query)
#conn.commit() 
query = "CREATE TABLE IF NOT EXISTS web_command(id integer primary key, name VARCHAR(100), url VARCHAR(1000))"
cursor.execute(query)
query = "INSERT INTO web_command VALUES (null,'trading view', 'https://in.tradingview.com/')"
cursor.execute(query)
conn.commit()