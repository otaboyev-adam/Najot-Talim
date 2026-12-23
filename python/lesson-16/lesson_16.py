import pandas as pd
data = {
    "Name": ["Ali", "Vali", "Sami", "Lola"],
    "Age": [23, 30, 27, 22],
    "Salary": [500, 800, 600, 450],
    "City": ["Tashkent", "Samarkand", "Bukhara", "Tashkent"]
}

df = pd.DataFrame(data)

df.loc[[0,2,3], ['Name', 'Age']]

df1 = pd.read_csv('leagues.csv')
df2 = pd.read_csv('clubs.csv')
df3 = pd.read_csv('matches.csv')
df4 = pd.read_csv('players.csv')
df5 = pd.merge(df1, df2, left_on='league_id', right_on='league_id', how= 'left')
df6 = pd.merge(df5, df4, left_on='club_id', right_on='club_id', how= 'left')
df7 = pd.merge(df3, df4, left_on= '')

# 1
df1[['league_name', 'founded_year']]

# 2
df5[df5['league_name'] == 'Premier League']['league_id'].count()

# 3
df2[df2['founded_year'] > 2000]

# 4
df6[['player_name', 'club_name', 'age']]

# 5
df2[df2['club_name'] == 'FC Barcelona']

# 6
df4[df4['salary_monthly'] > 400]

# 7
df4[(df4['nationality'] == 'Portugal') | (df4['nationality'] == 'Brazil')]

# 8
df4[df4['age'] > 30]

# 9
df5[df5['league_name'] == 'Premier League']['club_name'].count()

# 10


# 11
df6.groupby('league_name', as_index=False)['player_id'].count()

# 12
