import polars as pl

dataframe_pl = pl.read_csv('files/products-100.csv')

# def convert_dollar_peso(dataframe, peso_dia):
#     dataframe['price'] = dataframe['Price'] * peso_dia
#     return dataframe

products_avail = dataframe_pl.filter(pl.col('Availability') == 'in_stock')

# mostrar solo las columas donde los pesos sean mayo 10000
# pesos_df = products_avail.with_columns((pl.col('Price') * 18.50).alias('pesos') & (('Price') < 1000))
# pesos_df = pesos_df.select('pesos')
# products_avail.with_columns(pl.col('Price').apply(lambda x: convert_dollar_peso(products_avail)))
# print(products_avail)
# Agregar una nueva columna "pesos" y filtrar solo los mayores a 10,000 pesos
# Agregar una nueva columna "pesos" y filtrar solo los mayores a 10,000 pesos
pesos_df = (
    products_avail
    .with_columns(
        (pl.col('Price') * 18.50).alias('pesos')
    )
    .filter(pl.col('pesos') > 10000)
    .select(['Name', 'Price', 'pesos'])
)

# Mostrar resultado
print(pesos_df)
