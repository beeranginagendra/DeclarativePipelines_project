import dlt

# creating empty streaming table

sales_expectations = {
    "rule_1" : "sales_id is not null"
}

dlt.create_streaming_table(
    name = 'sales_stg',
    expect_all_or_drop = sales_expectations
)

@dlt.append_flow(target='sales_stg')
def east_sales():
    df = dlt.read_stream('dlt_project.source.sales_east')
    return df


@dlt.append_flow(target='sales_stg')
def west_sales():
    df = dlt.read_stream('dlt_project.source.sales_west')
    return df





