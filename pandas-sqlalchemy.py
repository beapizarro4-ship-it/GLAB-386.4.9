import pandas as pd
from sqlalchemy import create_engine, text


# Create engine        "mysql+mysqldb://user:password@localhost:3306/classicmodels"
engine = create_engine("mysql+mysqldb://root:Root@localhost:3306/classicmodels")

# Queries
sql_query_order = """ select orderNumber, productCode, priceEach, orderLineNumber, quantityOrdered FROM orderdetails; """

sql_query_product = """ select * FROM products """

# Open the database connection and query db
with engine.connect() as my_conn:
    my_data = pd.read_sql(text(sql_query_product), my_conn)
    print(my_data)

    print(my_data.head(10))
 
    products_df = pd.read_sql(text(sql_query_product),my_conn,index_col ='productCode')
    print(products_df)
 
    print(products_df[['buyPrice','productName']].head(10))
 
    print("\nBasic Statistics:")
    print(products_df.describe())
 
    print(products_df.dtypes)
 
    print(products_df.shape) # Get the number of rows and columns.
    print(products_df.shape[0]) # Get the number of rows only.
    print(products_df.shape[1]) # Get the number of columns only
 
    print("\nMissing Values:")
    print(products_df.isnull().sum())
 
  	# Grouping and Aggregations
  	# Example: Group by 'productLine' and calculate the total quantityInStock and average price for each productLine

    grouped_df = products_df.groupby('productLine').agg({'quantityInStock': 'sum', 'buyPrice': 'mean'}).reset_index()
    print("\nGrouped Data:")
    print(grouped_df)

 
   	#Using Order table
    orders_prod_df = pd.read_sql(text(sql_query_order),my_conn)
    print("Sample of the 'orders' DataFrame:")
    print(orders_prod_df.head())
 
    orders_prod_df['totalCost'] = orders_prod_df['priceEach'] * orders_prod_df['quantityOrdered']
   	 # Group by 'orderNumber' and sum 'totalCost' for each group
    grouped_df = orders_prod_df.groupby('orderNumber')['totalCost'].sum().reset_index()
    print(grouped_df)
