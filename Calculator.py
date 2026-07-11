import pandas as pd
import sqlite3

print("🚀 ESG Data Pipeline Starting...\n")

# 1. EXTRACT: Generating data directly in Python memory (No CSV needed!)
print("Extracting data...")
usage_data = pd.DataFrame({
    'Date': ['2023-10-01', '2023-10-01'],
    'Department': ['Manufacturing', 'Logistics'],
    'Energy_Type': ['Electricity', 'Diesel'],
    'Quantity': [5000, 200],
    'Unit': ['kWh', 'Liters']
})

factors_data = pd.DataFrame({
    'Energy_Type': ['Electricity', 'Diesel'],
    'Emission_Factor': [0.82, 2.68],
    'Unit': ['kg CO2e / kWh', 'kg CO2e / Liter']
})

# 2. TRANSFORM: Merging data and calculating emissions
print("Applying transformations and calculations...")
merged_df = pd.merge(usage_data, factors_data, on='Energy_Type', how='left')
merged_df['Total_Emissions_kgCO2e'] = merged_df['Quantity'] * merged_df['Emission_Factor']

# Final table structure
final_report = merged_df[['Date', 'Department', 'Energy_Type', 'Quantity', 'Total_Emissions_kgCO2e']]
print("\n📊 Final Report Ready:")
print(final_report)

# 3. LOAD: Inserting data into the database
print("\nLoading data into the database...")
conn = sqlite3.connect('green_energy_records.db')
final_report.to_sql('carbon_emissions', conn, if_exists='replace', index=False)
conn.close()

print("\n✅ Success! Data pipeline ran perfectly and database is created.")