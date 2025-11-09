import pandas as pd

def clean_phones(dataframe, column_name:str):
    dataframe[column_name] = dataframe[column_name].str.strip()
    dataframe[column_name] = dataframe[column_name].str.replace('.', '', regex=False)
    dataframe[column_name] = dataframe[column_name].str.replace('x', '', regex=False)
    dataframe[column_name] = dataframe[column_name].str.replace('-', '', regex=False)
    return dataframe

#  Cargar datos
customers_df = pd.read_csv('files/customers-100.csv')
# print(customers_df.columns)
# print(customers_df.head())
# print(customers_df.tail())
# print(customers_df.info())
# print(customers_df.to_markdown())

# renombrar columnas
customers_df.rename(columns={
    'Customer Id':'customer_id', 
    'First Name' : 'first_name', 
    'Last Name':'last_name', 
    'Company':'company', 
    'City':'city',
    'Country':'country',
    'Phone 1':'phone_1', 
    'Phone 2':'phone_2', 
    'Email':'email', 
    'Subscription Date':'subscription_date', 
    'Website':'website' 
    }, inplace=True)
# print(customers_df.columns)
# print(f"customers number is: {len(customers_df.index)}")

customers_df['phone_1_clean'] = customers_df['phone_1'].str.replace('.', '')
customers_df['phone_2_clean'] = customers_df['phone_2'].str.replace('x', '')

customers_df.apply(lambda x: clean_phones(customers_df, 'phone_1'), axis=1)
customers_df.apply(lambda x: clean_phones(customers_df, 'phone_2'), axis=1)
print(customers_df.head().to_markdown())

# Limpiar teléfonos (sin usar apply)
# customers_df = clean_phones(customers_df, 'phone_1')
# customers_df = clean_phones(customers_df, 'phone_2')

# print(customers_df[['phone_1', 'phone_2']].head().to_markdown())