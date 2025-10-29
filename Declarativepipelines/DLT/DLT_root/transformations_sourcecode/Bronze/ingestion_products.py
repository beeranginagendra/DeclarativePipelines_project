import dlt

products_expectations = {
    "rule_1" : "product_id is not null",
    "rule_2" : "price >= 0"
}

@dlt.table(
    name="products_stg"
)
@dlt.expect_all(products_expectations)
def products_stg():
    df = dlt.read_stream('dlt_project.source.products')
    return df