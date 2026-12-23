import pandas as pd
import matplotlib.pyplot as plt





## 1

df = pd.read_csv('bmw_global_sales_2018_2025.csv')
df1 = df[['Model', 'Units_Sold']]
df2 = df1.groupby('Model', as_index=False).agg({
    'Units_Sold': 'sum'
})

plt.figure(figsize=(10,6))
bars = plt.bar(df2['Model'], df2['Units_Sold'], 
               color=plt.cm.viridis(range(len(df2))))
for bar in bars:
    plt.text(bar.get_x() + bar.get_width()/2, 
             bar.get_height(), 
             f"{bar.get_height():,}", 
             ha='center', va='bottom', fontsize=9)
plt.title("BMW Global Sales (2018–2025)", fontsize=14, weight='bold')
plt.xlabel("Model")
plt.ylabel("Units Sold")
plt.xticks(rotation=45)
plt.tight_layout()








# ## 2

df3 = df[['Model', 'Revenue_EUR']]
df4 = df3.groupby('Model', as_index=False).agg({
    'Revenue_EUR': 'sum'
})

plt.figure(figsize=(10,6))
bars = plt.barh(df4['Model'], df4['Revenue_EUR']/1e9, 
                color=plt.cm.plasma(range(len(df4))))
for bar in bars:
    plt.text(bar.get_width(), bar.get_y() + bar.get_height()/2,
             f"{bar.get_width():,.0f} B€",
             ha='left', va='center', fontsize=9)
plt.title("BMW Global Revenue (2018–2025)", fontsize=14, weight='bold')
plt.xlabel("Revenue (Billion €)")
plt.ylabel("Model")
plt.tight_layout()








# ## 3

df5 = df[['Year', 'Revenue_EUR']]
df6 = df5.groupby('Year', as_index=False).agg({
    'Year': 'max',
    "Revenue_EUR": 'sum'
}).sort_values(by='Year')

plt.plot(df6['Year'], df6['Revenue_EUR'], 
         marker='o',
         linestyle='-',
         linewidth=2.5,
         color='dodgerblue',
         label='Total Revenue')
plt.grid(True, linestyle='--', alpha=0.7)
plt.legend()








## 4

df5 = df[['Region', 'Revenue_EUR']]
df6 = df5.groupby('Region', as_index=False).agg({
    'Region': 'max',
    "Revenue_EUR": 'sum'
}).sort_values(by='Region')

df_region = df.groupby('Region')['Revenue_EUR'].sum().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
df_region.plot(kind='bar', color='royalblue', edgecolor='black')
plt.title('Total Revenue by Region', fontsize=14, fontweight='bold')
plt.ylabel('Revenue (EUR)', fontsize=12)
plt.xlabel('Region', fontsize=12)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}B'))
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.show()








# ## 5

df7 = df[['Year', 'Month', 'Revenue_EUR']]
df8 = df7.groupby(['Year', 'Month'], as_index=False).agg({
    'Year': 'max',
    'Month': 'max',
    "Revenue_EUR": 'mean'
}).sort_values(by=['Year', 'Month'])

df8['Date'] = pd.to_datetime(df8[['Year', 'Month']].assign(DAY=1))
plt.figure(figsize=(10,6))
plt.plot(df8['Date'], df8['Revenue_EUR'])
plt.title("Monthly Revenue Over Time")
plt.xlabel("Date")
plt.ylabel("Revenue (EUR)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()







## 6

df9 = df[['Year', 'Premium_Share']]
df10 = df9.groupby('Year', as_index=False).agg({
    'Year': 'max',
    'Premium_Share': 'mean'
}).sort_values(by=['Year', 'Premium_Share'])

plt.figure(figsize=(8,5))
plt.plot(df10['Year'], df10['Premium_Share'], marker='o')
plt.title("Average Premium Share by Year")
plt.xlabel("Year")
plt.ylabel("Premium Share")
plt.grid(True)
plt.show()







## 7

df11 = df[['Year', 'Region', 'Revenue_EUR']]
df12 = df11.groupby(['Year', 'Region'], as_index=False).agg({
    'Year': 'max',
    "Region": 'max',
    'Revenue_EUR': 'sum'
}).sort_values(by=['Year', 'Region'])

plt.figure(figsize=(10,6))
for region in df12['Region'].unique():
    data = df12[df12['Region'] == region]
    plt.plot(data['Year'], data['Revenue_EUR'], marker='o', label=region)
plt.title("Revenue by Region Over Time")
plt.xlabel("Year")
plt.ylabel("Revenue (EUR)")
plt.legend()
plt.grid(True)
plt.show()