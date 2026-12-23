import pandas as pd

# df = pd.read_csv('Walmart_Sales.csv')

# # df[((df['Date'] == '19-02-2010') | (df['Date'] == '26-03-2010')) & ((df['Weekly_Sales'] > 1900000) & (df['Weekly_Sales'] < 2000000))]

# df.groupby("Date", as_index=False).agg({
#     "Fuel_Price": "max",
#     "CPI": "min",
#     "Temperature": "mean",
#     "Weekly_Sales": "sum"
# })


df1 = pd.read_csv('Amazon Sale Report.csv')

df2 = df1.groupby("Category", as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False).head(2)

df3 = df1.groupby("Date", as_index=False)["Amount"].sum()

df4 = df1.groupby("ship-city", as_index=False)['Amount'].sum().sort_values(by='Amount', ascending=False).head(5)

df5 = df1[df1['Date'] == '05-31-22'].groupby("Date", as_index=False)['Amount'].sum()

df6 = df1.groupby(["ship-state", "Date"], as_index=False).agg({
    "index": "count",
    "Amount": "sum"
}).rename(columns={"index": "Total quantity", "Amount": "Total amount"})
df6.to_csv("6-puzzle_output.csv")


df7 = df1[df1["B2B"] == True].groupby('Category' as_index=False).agg({
    "index": "mean",
    "Amount": "mean"
}).rename(columns={'index': 'avg quantity', "Amount": "avg amount"})


df8 = df1.groupby("Category", as_index=False)['Amount'].sum()
df9= df8[df8['Amount'] > 1000]
df9.to_csv('8-puzzle_output.csv')