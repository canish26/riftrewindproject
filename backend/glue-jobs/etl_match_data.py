from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.dynamicframe import DynamicFrame

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Read raw matches as a DynamicFrame (assume S3 bucket setup)
matches = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": ["s3://lol-raw-data/"]},
    format="json"
)
df = matches.toDF()

# Example: basic aggregation
agg_stats = df.groupBy("puuid").agg(
    {"kills": "avg", "deaths": "avg", "assists": "avg"}
).withColumnRenamed("avg(kills)", "avg_kills") \
  .withColumnRenamed("avg(deaths)", "avg_deaths") \
  .withColumnRenamed("avg(assists)", "avg_assists")

agg_dynamic = DynamicFrame.fromDF(agg_stats, glueContext, "agg_dynamic")
glueContext.write_dynamic_frame.from_options(
    frame=agg_dynamic,
    connection_type="s3",
    connection_options={"path": "s3://lol-processed-data/aggregates/"},
    format="parquet"
)
