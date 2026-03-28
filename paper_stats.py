import pandas as pd

# Load the cleaned file
df = pd.read_csv('cleaned_nyc_311_2022.csv', low_memory=False)

print("--- METADATA FOR YOUR SUMMARY ---")
print(f"1. Final Row Count: {len(df):,}")

# Identifying the correct column name for complaints
# It's likely 'problem_formerly_complaint_type'
complaint_col = 'problem_formerly_complaint_type' if 'problem_formerly_complaint_type' in df.columns else 'complaint_type'

print(f"\n2. Top 5 Complaint Types in your target areas ({complaint_col}):")
print(df[complaint_col].value_counts().head(5))

print("\n3. Missing Values (Top 5 for your report):")
print(df.isnull().sum().sort_values(ascending=False).head(5))

# Average Resolution Time calculation
df['created_date'] = pd.to_datetime(df['created_date'])
df['closed_date'] = pd.to_datetime(df['closed_date'])
df['res_hours'] = (df['closed_date'] - df['created_date']).dt.total_seconds() / 3600
mean_hours = df['res_hours'].mean()

print(f"\n4. Mean Resolution Time: {round(mean_hours, 2)} hours")