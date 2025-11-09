import pandas as pd

def convert_dollar_peso(dataframe, peso_dia):
    dataframe['price'] = dataframe['Price'] * peso_dia
    return dataframe

products_df = pd.read_csv('files/products-100.csv')
print(products_df.info())
products_more = products_df.loc[
    (products_df['Availability'] == 'in_stock') & (products_df['Price'] < 1000)
    ]

# & products_df.loc[products_df['Color']== 'Black']

# Convertir precios de dólar a peso (ejemplo: 18.5 pesos por dólar)
products_more.apply(lambda x: convert_dollar_peso(products_more, 18.50), axis=1)
print(products_more.head().to_markdown())