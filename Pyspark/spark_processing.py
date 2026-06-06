import os

os.environ["SPARK_LOCAL_IP"] = "127.0.0.1"
os.environ["SPARK_LOCAL_HOSTNAME"] = "localhost"

from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("HealthcareSparkProcessing") \
    .master("local[*]") \
    .config("spark.driver.host", "127.0.0.1") \
    .config("spark.driver.bindAddress", "127.0.0.1") \
    .getOrCreate()

data = [
    (1, "Completed"),
    (2, "Cancelled"),
    (3, "Scheduled"),
    (4, "No Show"),
    (5, "Completed")
]

df = spark.createDataFrame(data, ["event_id", "appointment_status"])

df.show()

df.groupBy("appointment_status").count().show()

spark.stop()
