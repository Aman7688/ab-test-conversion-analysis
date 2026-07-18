import pandas as pd

df = pd.read_csv('data/ab_data.csv')

# Remove mismatched rows (group doesn't match landing_page)
df_clean = df[((df['group'] == 'control') & (df['landing_page'] == 'old_page')) |
              ((df['group'] == 'treatment') & (df['landing_page'] == 'new_page'))]

# Remove duplicate users (keep first occurrence)
df_clean = df_clean.drop_duplicates(subset='user_id', keep='first')

print("Cleaned shape:", df_clean.shape)
print(df_clean['group'].value_counts())

df_clean.to_csv('ab_data_cleaned.csv', index=False)
# Conversion rate by group
conversion_rates = df_clean.groupby('group')['converted'].mean()
print()
print("Conversion rates:")
print(conversion_rates)

# Sample sizes and conversions for the test
control = df_clean[df_clean['group'] == 'control']['converted']
treatment = df_clean[df_clean['group'] == 'treatment']['converted']

print()
print(f"Control: n={len(control)}, conversions={control.sum()}")
print(f"Treatment: n={len(treatment)}, conversions={treatment.sum()}")
from statsmodels.stats.proportion import proportions_ztest

# Successes and sample sizes
successes = [control.sum(), treatment.sum()]
n_obs = [len(control), len(treatment)]

z_stat, p_value = proportions_ztest(successes, n_obs)

print()
print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.4f}")

if p_value < 0.05:
    print("Result: Statistically significant difference (reject null hypothesis)")
else:
    print("Result: No statistically significant difference (fail to reject null hypothesis)")
    import matplotlib.pyplot as plt

rates = df_clean.groupby('group')['converted'].mean()

plt.figure(figsize=(7,5))
plt.bar(rates.index, rates.values, color=['#4C72B0', '#DD8452'])
plt.ylabel('Conversion Rate')
plt.title('Conversion Rate: Control vs Treatment\n(p=0.19, not statistically significant)')
plt.ylim(0, 0.15)
for i, v in enumerate(rates.values):
    plt.text(i, v + 0.002, f"{v:.2%}", ha='center')
plt.tight_layout()
plt.savefig('conversion_rate_comparison.png', dpi=150)
plt.show()