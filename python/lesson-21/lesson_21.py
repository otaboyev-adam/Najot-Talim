import os
import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt


engine = create_engine(
     f"postgresql://postgres:{os.getenv('PGPASSWORD', 'your_password')}@localhost:5432/postgres"
)



## tables
df = pd.read_sql("SELECT * FROM sh.sales", engine)
df['time_id'] = pd.to_datetime(df['time_id'])
df['year'] = df['time_id'].dt.year
df['month'] = df['time_id'].dt.month_name()
df['month_num'] = df['time_id'].dt.month
names = pd.read_sql('SELECT * FROM sh.customers', engine)
names['full_name'] = (names['cust_last_name'] + ' ' + names['cust_first_name'])
products = pd.read_sql('SELECT * FROM sh.products', engine)







## 1
df1 = df[['cust_id', 'amount_sold']]
df1 = df1.groupby('cust_id', as_index=False).agg({
    'amount_sold': 'sum'
})
df1.sort_values('amount_sold', ascending=False, inplace=True)
df1['rank'] = df1['amount_sold'].rank(method='dense', ascending=False)
df2 = df1.merge(names, on='cust_id', how='inner')
df2[df2['rank'] <= 5][['full_name', 'amount_sold', 'rank']]



top5 = df2[df2['rank'] <= 5][['full_name', 'amount_sold', 'rank']]
plt.figure(figsize=(8,5))
plt.bar(top5['full_name'], top5['amount_sold'], color='skyblue')
plt.xlabel("Customer")
plt.ylabel("Amount Sold")
plt.title("Top 5 Customers by Sales")
plt.xticks(rotation=45, ha='right')
for i, v in enumerate(top5['amount_sold']):
    plt.text(i, v + 1000, f"{v:.0f}", ha='center')
plt.tight_layout()
plt.show()






## 2
df3 = df.groupby('prod_id', as_index=False).agg({
    'amount_sold': 'sum'
})
df3.sort_values(by='amount_sold', ascending=False, inplace=True)
df3['rank'] = df3['amount_sold'].rank(method='dense', ascending=False)
df3 = df3.merge(products, on='prod_id', how='inner')
df3[df3['rank'] <= 5][['prod_name', 'amount_sold', 'rank']]



top5_products = df3[df3['rank'] <= 5][['prod_name', 'amount_sold', 'rank']]
plt.figure(figsize=(10,6))
plt.barh(top5_products['prod_name'], top5_products['amount_sold'], color='steelblue')
plt.xlabel("Amount Sold")
plt.ylabel("Product")
plt.title("Top 5 Products by Sales")
for i, v in enumerate(top5_products['amount_sold']):
    plt.text(v + 50000, i, f"{v:,.0f}", va='center')
plt.tight_layout()
plt.show()







 ## 3
df4 = df.groupby('year', as_index=False).agg({
    'amount_sold': 'sum'
}).rename(columns={'amount_sold': 'revenue'})



top_revenue = df4[['year', 'revenue']]
plt.figure(figsize=(8,5))
plt.plot(top_revenue['year'], top_revenue['revenue'], 
         marker='o', linestyle='-', color='darkorange')
plt.xlabel("Year")
plt.ylabel("Revenue")
plt.title("Revenue Trend by Year")
for x, y in zip(top_revenue['year'], top_revenue['revenue']):
    plt.text(x, y + 200000, f"{y:,.0f}", ha='center')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()





## 4
df5 = names.merge(df, on='cust_id', how='right')[['cust_state_province', 'amount_sold']]
df6 = df5.groupby('cust_state_province', as_index=False).agg({
    'amount_sold': 'sum'
}).sort_values(by='amount_sold', ascending=False)
df6['rank'] = df6['amount_sold'].rank(method='dense', ascending=False)
df6[df6['rank'] <= 5][['cust_state_province', 'amount_sold', 'rank']]




top5_states = df6[df6['rank'] <= 5][['cust_state_province', 'amount_sold', 'rank']]
plt.figure(figsize=(10,6))
bars = plt.barh(top5_states['cust_state_province'], 
                top5_states['amount_sold'], 
                color='mediumseagreen')
plt.xlabel("Amount Sold")
plt.ylabel("State / Province")
plt.title("Top 5 States/Provinces by Sales")
for bar, value in zip(bars, top5_states['amount_sold']):
    plt.text(value + 50000, bar.get_y() + bar.get_height()/2,
             f"{value:,.0f}", va='center')
plt.gca().invert_yaxis()
plt.tight_layout()
plt.show()






## 5   5 ta yil bo'lsa 60 ta qator bo'lib ketmasin deb hammasini qo'shib yubordim.
df7 = df.groupby('month', as_index=False).agg({
    'amount_sold': 'mean',
    'month_num': 'max'
}).rename(columns={'amount_sold': 'revenue'})
df7.sort_values(by='month_num')


top_months = df7.sort_values(by='month_num')[['month', 'revenue', 'month_num']]
plt.figure(figsize=(10,6))
plt.plot(top_months['month'], top_months['revenue'], 
         marker='o', linestyle='-', color='royalblue', linewidth=2)
plt.fill_between(top_months['month'], top_months['revenue'], 
                 color='lightblue', alpha=0.4)
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.title("Monthly Revenue Trend")
for x, y in zip(top_months['month'], top_months['revenue']):
    plt.text(x, y + 1, f"{y:.2f}", ha='center')
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()
plt.show()










## 6
df8 = df.merge(products, on='prod_id', how='right')[['prod_category', 'quantity_sold']]
df8.groupby('prod_category', as_index=False).agg({
    'quantity_sold': 'sum'
}).sort_values(by='quantity_sold', ascending=False)



top_categories = df8.groupby('prod_category', as_index=False).agg({
    'quantity_sold': 'sum'
})
plt.figure(figsize=(8,8))
plt.pie(top_categories['quantity_sold'], 
        labels=top_categories['prod_category'], 
        autopct='%1.1f%%', 
        startangle=140, 
        colors=plt.cm.Set3.colors)
plt.title("Sales Distribution by Product Category")
plt.tight_layout()
plt.show()