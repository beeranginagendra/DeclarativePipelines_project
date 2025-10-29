import dlt

customers_expectations = {
    "rule_1" : "customer_id is not null",
    "rule_2" : "customer_name is not null"
}

@dlt.table(
    name="customers_stg"
)
@dlt.expect_all_or_drop(customers_expectations)
def customers_stg():
    df = dlt.read_stream('dlt_project.source.customers')
    return df