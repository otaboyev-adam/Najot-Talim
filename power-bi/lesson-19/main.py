import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv('ds_salaries.csv')

# Filter for Data Analyst-related roles and use USD-normalized salary
mask = df['job_title'].str.contains('Data Analyst', case=False, na=False)
data_analyst = df.loc[mask, 'salary_in_usd'].dropna().astype(float)

if data_analyst.empty:
    raise ValueError('No Data Analyst records found in ds_salaries.csv')

percentile_below = (data_analyst < 95000).mean() * 100
percentile_above = (data_analyst > 95000).mean() * 100

print(f'Total Data Analyst rows: {len(data_analyst)}')
print(f'Percent below $95,000: {percentile_below:.1f}%')
print(f'Percent above $95,000: {percentile_above:.1f}%')
print('Quartiles (USD):', data_analyst.quantile([0.25, 0.5, 0.75]).to_dict())

# Create a visual report
plt.figure(figsize=(10, 6))
plt.hist(data_analyst, bins=15, color='#4C72B0', edgecolor='black')
plt.axvline(95000, color='red', linestyle='--', linewidth=2, label='$95,000 (company pay)')
plt.title('Data Analyst Salary Distribution in ds_salaries.csv')
plt.xlabel('Salary in USD')
plt.ylabel('Number of Data Analyst records')
plt.legend()
plt.grid(alpha=0.3, axis='y')
plt.tight_layout()
report_path = 'data_analyst_salary_report.png'
plt.savefig(report_path)
print(f'Visual report saved to: {report_path}')
plt.show()