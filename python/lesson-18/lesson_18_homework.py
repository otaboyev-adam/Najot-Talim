import pandas as pd

# def replace_employee_id(employees: pd.DataFrame, employee_uni: pd.DataFrame) -> pd.DataFrame:
#     result = pd.merge(employees, employee_uni, on='id', how='left')
#     return result[['unique_id', 'name']]

# def sales_analysis(sales: pd.DataFrame, product: pd.DataFrame) -> pd.DataFrame:
#     result = pd.merge(sales, product, on='product_id', how='left')
#     return result[['product_name', 'year', 'price']]


data = [[1, 23], [2, 9], [4, 30], [5, 54], [6, 96], [7, 54], [8, 54]]
visits = pd.DataFrame(data, columns=['visit_id', 'customer_id']).astype({'visit_id':'Int64', 'customer_id':'Int64'})
data = [[2, 5, 310], [3, 5, 300], [9, 5, 200], [12, 1, 910], [13, 2, 970]]
transactions = pd.DataFrame(data, columns=['transaction_id', 'visit_id', 'amount']).astype({'transaction_id':'Int64', 'visit_id':'Int64', 'amount':'Int64'})

def find_customers(visits: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    result = pd.merge(transactions, visits, on='visit_id', how='right')
    df = result[result['amount'].isna()]
    df = df.groupby('customer_id')['customer_id']['visit_id'].count()
    return df


def find_customers(visits: pd.DataFrame, transactions: pd.DataFrame) -> pd.DataFrame:
    result = pd.merge(transactions, visits, on='visit_id', how='right')
    df = result[result['amount'].isna()]
    df = df.groupby('customer_id')['visit_id'].count().reset_index(name='count_no_trans')
    return df


def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    weather['last_day'] = weather['temperature'].shift(1)
    return weather[weather['temperature'] > weather['last_day']][['id']]