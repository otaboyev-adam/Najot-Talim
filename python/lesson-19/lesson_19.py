import pandas as pd

# df = pd.DataFrame({
#     'name': ['Ali','Vali','Sami','John'],
#     'region': ['Tashkent','Samarkand','Tashkent','Bukhara'],
#     'sales': [1200, 800, 1500, 400]
# })

# df['status'] = df['sales'].map(lambda x: 'Medium' if x > 1500 else ('Standart' if 1500 >=x > 800 else 'Basic'))
# df['statuszeroone'] = df['status'].map(lambda x: '1' if x == 'active' else '0')


# # import pandas as pd

# df = pd.DataFrame({
#     'customer': ['Ali','Vali','Sami','John','Hasan','Olim'],
#     'region': ['Tashkent','Samarkand','Tashkent','Bukhara','Samarkand','Khiva'],
#     'sales': [1200, 800, 1500, 400, 950, 2000],
#     'status': ['active','inactive','active','inactive','active','active']
# })


# df['statuszeroone'] = df['status'].map(lambda x: '1' if x == 'active' else '0')

# df['bonus'] = df['sales'].map(lambda x: x * 0.05)

# df['segment'] = df['sales'].map(lambda x: 'VIP' if x >= 1500 else 'standart' if x >= 900 else 'Basic')

# df['region2'] = df['region'].map(lambda x: x if x in ['Tashkent', 'Samarkand', 'Bukhara'] else 0)

# df['sales'] = df['sales'].map(lambda x: str(float(x) / 100) + 'K')


# df['Bonus2'] = df.apply(lambda x: x['sales'] * 0.8 if x['region'] == 'Tashkent' else x['sales'] * 0.9, axis=1)








df = pd.DataFrame({
    'customer': ['Ali','Vali','Sami','John','Hasan','Olim'],
    'region': ['Tashkent','Samarkand','Tashkent','Bukhara','Samarkand','Khiva'],
    'sales': [1200, 800, 1500, 400, 0, 2000],
    'profit': [300, 120, 500, 50, 200, 800]
})





df['profit_margin'] = df.apply(lambda x: 0 if x['sales'] == 0 else x['profit'] / x['sales'], axis=1)

df['customer_score'] = df.apply(lambda x: 100 if x['region'] == 'Tashkent' and x['sales'] >= 1000 else '80' if x['sales'] >= 1000 else 50, axis=1)

df['risk_level'] = df.apply(lambda x: 'Safe' if x['profit_margin'] >= 0.4 else 'Medium Rsik' if x['profit_margin'] >= 0.2 else 'High Risk', axis=1)

df['status'] = df.apply(lambda x: 'VIP' if x['sales'] >= 1500 else 'Standart' if x['sales'] >= 900 else 'Basic', axis=1)
df[['customer', 'status', 'region']]

df['grade'] = df.apply(lambda x: 'A' if x['sales'] + x['profit'] >= 2500 else 'B' if x['sales'] + x['profit'] >= 1500 else 'C' if x['sales'] + x['profit'] >= 1000 else 'D', axis=1)