from pyspark.sql.functions import col

def clean_data(df):
    df = df.dropna()
    df = df.withColumn('model_clean', col('model').cast('string'))
    return df

def transform_data(df):
    # Aggregations or transformations
    df_agg = df.groupBy('model').count()
    return df_agg

if __name__ == "__main__":
    # df from ingestion
    cleaned = clean_data(df)
    transformed = transform_data(cleaned)