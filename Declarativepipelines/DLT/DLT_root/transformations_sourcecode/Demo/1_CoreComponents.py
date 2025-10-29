# import dlt


# #create streaming table

# @dlt.table(
#     name = 'first_stream_table'
# )

# def first_stream_table():

#     df = spark.readStream.table('dlt_project.source.orders')
#     return df

# # create materilialized view
# @dlt.table(
#     name = 'first_mat_view'
# )
# def first_mat_view():

#     df = spark.read.table('dlt_project.source.orders')
#     return df

# # creating views
# @dlt.view(
#     name = 'first_batch_view'
# )
# def first_batch_view():

#     df = spark.read.table('dlt_project.source.orders')
#     return df

# @dlt.view(
#     name = 'first_stream_view'
# )
# def first_stream_view():

#     df = spark.readStream.table('dlt_project.source.orders')
#     return df









