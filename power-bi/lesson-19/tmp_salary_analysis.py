import pandas as pd

df = pd.read_csv('ds_salaries.csv')
mask = df['job_title'].str.contains('Data Analyst', case=False, na=False)
data_analyst = df.loc[mask, 'salary_in_usd'].dropna().astype(float)
percentile = (data_analyst < 95000).mean() * 100
above_share = (data_analyst > 95000).mean() * 100
count_below = (data_analyst < 95000).sum()
count_equal = (data_analyst == 95000).sum()
count_above = (data_analyst > 95000).sum()
print(f'total_rows={len(df)}')
print(f'data_analyst_rows={len(data_analyst)}')
print(f'percentile_below={percentile}')
print(f'count_below={count_below}')
print(f'count_equal={count_equal}')
print(f'count_above={count_above}')
print('quartiles=', data_analyst.quantile([0.25,0.5,0.75]).to_dict())
