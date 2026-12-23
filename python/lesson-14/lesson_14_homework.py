import pandas as pd

df = pd.DataFrame({

"Name": ["Ali", "Vali", "Hasan", "Husan", "Olim"],

"Age": [25, 30, 28, 35, 40],

"Salary": [3000, 4500, 4000, 5000, 6000]

})

# 1 - vazifa

avg = df['Age'].mean()

max1 = df['Salary'].max()

df['Bonus'] = df['Salary'] * 0.1

# 2 - vazifa 

df1 = df[df["Age"] > 30]

df2 = df[df["Salary"] <= 4000]

df.drop("Salary", axis=1)

# 3 - vazifa

df3 = df[df['Age'] <= 30]
df3['Status'] = 'Junior'
df4 = df[df['Age'] > 30]
df4['Status'] = 'Senior'

df4 = pd.concat([df3, df4])

# 4 - vazifa

df5 = df[df['Salary'] == df['Salary'].max()]

# 5 - vazifa

df6 = df[df['Age'] > df['Age'].mean()]

# 6 - vazifa

df7 = df[df['Age'] < 30]
df7['Salary'] = df7['Salary'] * 1.2
df8 = df[df['Age'] >= 30]
df9 = pd.concat([df7, df8])