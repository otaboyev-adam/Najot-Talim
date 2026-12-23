import matplotlib.pyplot as plt
import pandas as pd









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














df3 = df[['Model', 'Revenue_EUR']]
df4 = df3.groupby('Model', as_index=False).agg({
    'Revenue_EUR': 'sum'
})

plt.figure(figsize=(10,6))
bars = plt.barh(df4['Model'], df4['Revenue_EUR']/1e9, 
                color=plt.cm.plasma(range(len(df4))))

# Add labels on bars
for bar in bars:
    plt.text(bar.get_width(), bar.get_y() + bar.get_height()/2,
             f"{bar.get_width():,.0f} B€",
             ha='left', va='center', fontsize=9)

plt.title("BMW Global Revenue (2018–2025)", fontsize=14, weight='bold')
plt.xlabel("Revenue (Billion €)")
plt.ylabel("Model")
plt.tight_layout()