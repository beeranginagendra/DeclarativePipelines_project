
# import dlt
# from pyspark.sql import functions as F

# #creating staging table
# @dlt.table(
#     name = "staging_orders"
# )

# def staging_orders():

#     df = spark.readStream.table('dlt_project.source.orders')

#     return df

# # creating transformed table
# @dlt.view(
#     name = 'transformed_orders'
# )
# def transformed_orders():
#     df = dlt.read_stream('staging_orders')
#     df = df.withColumn('order_status', F.lower(df.order_status))
#     return df


# #create aggregated orders table
# @dlt.table(
#     name = 'aggregated_orders'
# )
# def aggregated_orders():
#     df = dlt.read_stream('transformed_orders')
#     df = df.groupBy('order_status').count()
#     return df

