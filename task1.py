from pyspark.sql import SparkSession

# Spark session create karo
spark = SparkSession.builder.appName("NetflixData").getOrCreate()

# CSV file read karo
df = spark.read.csv("data/netflix_titles.csv", header=True, inferSchema=True)

# Top 5 rows dikhao
df.show()

