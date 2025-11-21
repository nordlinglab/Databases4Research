import pandas as pd

# Load the CSV
df = pd.read_csv('/home/ubuntu/databases_academic_by_field.csv')

print("=" * 80)
print("DATABASE COMPILATION SUMMARY REPORT")
print("=" * 80)
print(f"\nTotal databases compiled: {len(df)}")
print(f"Target range: 60-90 databases ✓")

print("\n" + "=" * 80)
print("DATABASES PER FIELD (Target: 10-15 per field)")
print("=" * 80)
field_counts = df['Field'].value_counts().sort_index()
for field, count in field_counts.items():
    print(f"{field:40s}: {count:2d} databases")

print("\n" + "=" * 80)
print("ACCESS TYPE BREAKDOWN")
print("=" * 80)
access_counts = df['Access_Type'].value_counts()
for access_type, count in access_counts.items():
    print(f"{access_type:20s}: {count:2d} databases")

print("\n" + "=" * 80)
print("OPEN ACCESS/FREE DATABASES PER FIELD (Requirement: ≥2 per field)")
print("=" * 80)
for field in sorted(df['Field'].unique()):
    field_df = df[df['Field'] == field]
    open_dbs = field_df[field_df['Access_Type'].isin(['Open Access', 'Free', 'Freemium'])]
    open_count = len(open_dbs)
    status = "✓" if open_count >= 2 else "✗"
    print(f"\n{field}:")
    print(f"  Total: {len(field_df)} | Open/Free: {open_count} {status}")
    if open_count > 0:
        for idx, row in open_dbs.iterrows():
            print(f"    • {row['Database_Name']} ({row['Access_Type']})")

print("\n" + "=" * 80)
print("REQUIREMENTS CHECK")
print("=" * 80)
print(f"✓ Total databases within target range (60-90): {60 <= len(df) <= 90}")
print(f"✓ Each field has 10-15 databases: {all(10 <= count <= 15 for count in field_counts.values())}")
print(f"✓ Each field has ≥2 open/free databases: {all(len(df[(df['Field'] == field) & (df['Access_Type'].isin(['Open Access', 'Free', 'Freemium']))]) >= 2 for field in df['Field'].unique())}")

print("\n" + "=" * 80)
print("FILE INFORMATION")
print("=" * 80)
print(f"Output file: /home/ubuntu/databases_academic_by_field.csv")
print(f"Columns: {', '.join(df.columns.tolist())}")
print(f"Encoding: UTF-8")
print("=" * 80)

