import pandas as pd

df = pd.read_csv('data/ab_data.csv')

print("Shape:", df.shape)
print(df.head())
print()
print(df['group'].value_counts())
print()
print(df['converted'].value_counts())
# Check for mismatches between group and landing_page
mismatch = df[((df['group'] == 'control') & (df['landing_page'] == 'new_page')) |
              ((df['group'] == 'treatment') & (df['landing_page'] == 'old_page'))]

print("Mismatched rows:", mismatch.shape[0])

# Check for duplicate users
print("Duplicate user_ids:", df['user_id'].duplicated().sum())