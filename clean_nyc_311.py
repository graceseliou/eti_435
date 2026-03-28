import pandas as pd
import numpy as np

# 1. Load your specific dataset
file_name = '311_Service_Requests_from_2020_to_Present_20260321.csv'
df = pd.read_csv(file_name, low_memory=False)

# --- REQUIREMENT: COLUMN NAMING ---
# Standardize for Databricks: lowercase, no spaces, no special characters 
df.columns = [c.lower().replace(' ', '_').replace('(', '').replace(')', '').replace('-', '_') for c in df.columns]

# --- REQUIREMENT: INCONSISTENT FORMATTING (Dates) ---
# Convert strings to datetime objects for SLA analysis [cite: 19, 20]
date_cols = ['created_date', 'closed_date', 'due_date', 'resolution_action_updated_date']
for col in date_cols:
    df[col] = pd.to_datetime(df[col], errors='coerce')

# --- REQUIREMENT: INVALID OR ILLOGICAL VALUES ---
# Remove rows where closed_date is earlier than created_date 
initial_count = len(df)
df = df[df['closed_date'] >= df['created_date']]
print(f"Removed {initial_count - len(df)} rows with illogical timestamps.")

# --- REQUIREMENT: MISSING VALUES ---
# For 'Closed' tickets, a missing closed_date is a data failure [cite: 24, 30]
df = df.dropna(subset=['closed_date', 'incident_zip'])

# --- REQUIREMENT: DUPLICATE RECORDS ---
# Ensure 'unique_key' is truly unique
df = df.drop_duplicates(subset=['unique_key'])

# --- REQUIREMENT: INCONSISTENT FORMATTING (Dates) ---
# Specify the format to remove the UserWarning and speed up processing
date_cols = ['created_date', 'closed_date', 'due_date', 'resolution_action_updated_date']
for col in date_cols:
    df[col] = pd.to_datetime(df[col], format='%m/%d/%Y %I:%M:%S %p', errors='coerce')

# --- REQUIREMENT: SPARSITY FILTER ---
# Drop columns that are > 90% null to optimize Databricks performance 
threshold = len(df) * 0.9
df = df.dropna(thresh=threshold, axis=1)

# Save the cleaned file for your Part 1 submission
df.to_csv('cleaned_nyc_311_2022.csv', index=False)
print("Success: Cleaned file saved as 'cleaned_nyc_311_2022.csv'")