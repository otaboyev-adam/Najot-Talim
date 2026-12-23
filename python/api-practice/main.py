import os
import pandas as pd
import requests
from requests.auth import HTTPBasicAuth


# Fill these in via environment variables before running
USERNAME = os.getenv("SMARTUP_USERNAME", "your_username")
PASSWORD = os.getenv("SMARTUP_PASSWORD", "your_password")
FILIAL_ID = os.getenv("SMARTUP_FILIAL_ID", "86401")

# Confirmed by you
PROJECT_CODE = "trade"

URL = "https://smartup.online/b/anor/mxsx/mr/inventory$export"


def pull_inventory():
    headers = {
        "project_code": PROJECT_CODE,
        "filial_id": FILIAL_ID,
        "Content-Type": "application/json",
    }

    # Empty payload = pull all inventory
    payload = {
        "code": "",
        "begin_created_on": "",
        "end_created_on": "",
        "begin_modified_on": "",
        "end_modified_on": "",
    }

    response = requests.post(
        URL,
        json=payload,
        headers=headers,
        auth=HTTPBasicAuth(USERNAME, PASSWORD),
        timeout=60,
    )
    response.raise_for_status()

    data = response.json()
    inventory = data.get("inventory", [])

    product_rows = []
    group_rows = []

    for product in inventory:
        product_row = product.copy()

        groups = product_row.pop("groups", []) or []

        product_id = product.get("product_id")
        product_code = product.get("code")

        for group_index, group in enumerate(groups):
            group_rows.append({
                "product_id": product_id,
                "product_code": product_code,
                "group_index": group_index,
                **group,
            })

        product_rows.append(product_row)

    products_df = pd.DataFrame(product_rows)
    groups_df = pd.DataFrame(group_rows)

    return products_df, groups_df


products_df, groups_df = pull_inventory()

print("Products dataframe:")
print(products_df.head())
print(products_df.shape)

print("\nGroups dataframe:")
print(groups_df.head())
print(groups_df.shape)






products_df
groups_df