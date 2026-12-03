import sqlite3
import pandas as pd

conn = sqlite3.connect("fourth_down.db")

query = """SELECT posteam, COUNT(*) AS attempts 
FROM fourth_downs 
WHERE decision = 'go_for_it' 
GROUP BY posteam 
ORDER BY attempts DESC 
LIMIT 5"""


print(pd.read_sql(query, conn))
conn.close()