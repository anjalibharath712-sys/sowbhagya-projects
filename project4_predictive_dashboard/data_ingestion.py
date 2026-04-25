from pyspark.sql import SparkSession

def create_spark_session():
    spark = SparkSession.builder.appName("PredictiveDashboard").getOrCreate()
    return spark

def ingest_data(spark, filepath):
    df = spark.read.csv(filepath, header=True, inferSchema=True)
    return df

if __name__ == "__main__":
    spark = create_spark_session()
    df = ingest_data(spark, 'data/vehicular_data.csv')
    df.show()