import sqlite3
import pandas as pd

print("Checking database with SQL...\n")

# Connecting to the database
conn = sqlite3.connect('green_energy_records.db')

# Writing the SQL Query (For example, checking which department has the highest emissions)
query = """
SELECT Department, Total_Emissions_kgCO2e 
FROM carbon_emissions 
ORDER BY Total_Emissions_kgCO2e DESC;
"""

# Running the query and viewing the results
result = pd.read_sql_query(query, conn)
print(result)

conn.close()