import dlt

from pyspark.sql.functions import sum
# creating MAT business view


@dlt.table(
    name="business_sales"
)

def business_sales():
  df_sales = spark.read.table("fact_sales")
  df_products = spark.read.table("dim_products")
  df_customers = spark.read.table("dim_customers")

  df_join = (
        df_sales.join(
            df_customers,
            df_sales.customer_id == df_customers.customer_id,
            "inner"
        ).join(
            df_products,
            df_sales.product_id == df_products.product_id,
            "inner"
        ).select(
            "region",
            "category",
            "total_amount"
        )
    )
  

  df_agg = (
        df_join.groupBy("region", "category")
        .agg(sum("total_amount").alias("total_sales"))
    )
  
  return df_agg