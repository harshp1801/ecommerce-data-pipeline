import pandas as pd
import numpy as np
import logging
import json
from decimal import Decimal
from Table_schema import synthetic_tables

# curr planned tables = Events, Users, Prods 
# In future updates = Orders, order_details, Shipping_details, seller_info
# to deal with Object of type decimal is not JSON serializable.
def convert_types(obj):
    if isinstance(obj, Decimal):
        return float(obj)
    raise TypeError
def save_data(data,file_name):
    with open(f"raw_data/{file_name}.jsonl","w") as f:
        f.write(json.dumps(data,default = convert_types)+"\n")

def main():
    n_users = 500
    n_products = 80
    n_events = 5000
    users = []
    products = []
    events = []
    for i in range(1,n_users+1):
        users.append(synthetic_tables.generate_users(i))
    print(users)
    save_data(users,file_name = "users")

    for i in range(1,n_products+1):
        products.append(synthetic_tables.products_catalog(i))
    print(products)
    save_data(products,file_name = "products")

    for i in range(1,n_events+1):
        events.extend(synthetic_tables.events(i,np.random.randint(1,n_users+1),np.random.randint(1,n_products+1)))
    print(events)
    save_data(events,file_name = "events")

if __name__ == "__main__":
    main()




    
