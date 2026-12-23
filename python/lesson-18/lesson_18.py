import pandas as pd


# df = pd.DataFrame({
#     'employee': ['Ali','Vali','Sami','Lola','Sara','John','Mike'],
#     'department': ['IT','IT','HR','HR','HR','IT','HR'],
#     'salary': [1000,1500,800,900,1200,1100,900],
#     'date': pd.to_datetime([
#         '2024-01-01','2024-01-02','2024-01-01',
#         '2024-01-02','2024-01-03','2024-01-03','2024-01-04'
#     ])
# })

# df.sort_values(['department', 'date'], inplace=True)

# df['lead_salary'] = df.groupby('department')['salary'].shift(-1) - df['salary']
# df['cum_total'] = df['lead_salary'].cumsum()



df = pd.DataFrame({
    'employee': ['Ali','Vali','Sami','Lola','Sara','John','Mike','Anna','Tom','Zara'],
    'department': ['IT','IT','HR','HR','HR','IT','HR','IT','HR','IT'],
    'date': pd.to_datetime([
        '2024-01-01','2024-01-03','2024-01-01','2024-01-02','2024-01-03',
        '2024-01-04','2024-01-04','2024-01-05','2024-01-05','2024-01-06'
    ]),
    'sales': [200,350,150,180,220,400,210,300,190,500]
})

## 1
df.sort_values(['department', 'sales'], inplace=True, ascending=[True, False])
df['avg_sales_dep'] = df.groupby(['department'])[['sales']].transform('mean')

## 2
df.sort_values(['department', 'sales'], inplace=True, ascending=[True, False])
df['rank_by_sales'] = df.groupby('department')['sales'].rank(method='dense', ascending=False)

## 3
df.sort_values(['department', 'date'], inplace=True)
df['row_number_by_date'] = df.groupby('department')['date'].rank(method='first')

## 4
df.sort_values(['department', 'date'], inplace=True)
df['next_day_sales'] = df.groupby('department')['sales'].shift(-1)

## 5
df.sort_values(['department', 'date'], inplace=True)
df['cum_sales'] = df.groupby('department')['sales'].cumsum()

## 6
df.sort_values(['department', 'date'], inplace=True)
df['moving_avg_sales'] = df.groupby('department')['sales'].rolling(3).sum().reset_index(drop=True)

## 7
df.sort_values(['department', 'date'], inplace=True)
df['max_sales'] = df.groupby('department')['sales'].transform('max')

## 8
df.sort_values(['department', 'date'], inplace=True)
df['last_day_sales'] = df.groupby('department')['sales'].shift(1)
df['status'] = (if df['sales'] > df['last_day_sales']: return 'Growth' else: return 'Drop')

## 9
df.sort_values(['department', 'sales'], inplace=True, ascending=[True, False])
df['rank_by_sales'] = df.groupby('department')['sales'].rank(method='dense', ascending=False)
df[df['rank_by_sales'] <= 2]