import pandas as pd

# a = [
#     [2022, 24, 7],
#     [2024, 12, 6],
#     [2017, 11, 1]
# ]

# df = pd.DataFrame(a, columns=['year', 'day', 'month'])
# df['date'] = df['year'] + df['month'] + df['day']



df = pd.DataFrame({
    'employee': ['Ali','Vali','Sami','Lola','Sara','John','Mike'],
    'department': ['IT','IT','HR','HR','HR','IT','HR'],
    'salary': [1000,1500,800,900,1200,1100,900],
    'date': pd.to_datetime([
        '2024-01-01','2024-01-02','2024-01-01',
        '2024-01-02','2024-01-03','2024-01-03','2024-01-04'
    ])
})


df['day_name'] = df['date'].dt.day_name()

df['salary_by_day'] = df.groupby('day_name')['salary'].transform('sum')
df.sort_values('day_name', inplace=True)

df1 = df
df1['dense_rank'] = df['salary_by_day'].rank(method='dense', ascending=False)
df1[df1['dense_rank'] == 1].sort_values('dense_rank')




df2 = 