import pytest
from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, IntegerType, StringType
from src.product_category import get_product_category_pairs, get_products_without_categories, get_full_product_category_info

@pytest.fixture(scope="session")
def spark_session():
    """Создает Spark сессию для тестов"""
    return SparkSession.builder \
        .appName("ProductCategoryTest") \
        .master("local[2]") \
        .config("spark.sql.adaptive.enabled", "false") \
        .getOrCreate()

def test_get_product_category_pairs(spark_session):
    products_data = [(1, "Product A"), (2, "Product B"), (3, "Product C")]
    products_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("product_name", StringType(), True)
    ])
    products_df = spark_session.createDataFrame(products_data, products_schema)
    
    categories_data = [(1, "Category X"), (2, "Category Y")]
    categories_schema = StructType([
        StructField("category_id", IntegerType(), True),
        StructField("category_name", StringType(), True)
    ])
    categories_df = spark_session.createDataFrame(categories_data, categories_schema)
    
    relations_data = [(1, 1), (1, 2), (2, 1)]
    relations_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("category_id", IntegerType(), True)
    ])
    relations_df = spark_session.createDataFrame(relations_data, relations_schema)

    result_df = get_product_category_pairs(products_df, categories_df, relations_df)
    result = result_df.collect()

    expected = [
        ("Product A", "Category X"),
        ("Product A", "Category Y"),
        ("Product B", "Category X"),
        ("Product C", None)
    ]
    
    assert len(result) == len(expected)
    for i, row in enumerate(result):
        assert (row.product_name, row.category_name) == expected[i]

def test_get_products_without_categories(spark_session):
    products_data = [(1, "Product A"), (2, "Product B"), (3, "Product C")]
    products_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("product_name", StringType(), True)
    ])
    products_df = spark_session.createDataFrame(products_data, products_schema)
    
    relations_data = [(1, 1), (2, 1)]
    relations_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("category_id", IntegerType(), True)
    ])
    relations_df = spark_session.createDataFrame(relations_data, relations_schema)

    result_df = get_products_without_categories(products_df, relations_df)
    result = result_df.collect()

    assert len(result) == 1
    assert result[0].product_name == "Product C"

def test_get_full_product_category_info(spark_session):
    products_data = [(1, "Product A"), (2, "Product B"), (3, "Product C")]
    products_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("product_name", StringType(), True)
    ])
    products_df = spark_session.createDataFrame(products_data, products_schema)
    
    categories_data = [(1, "Category X"), (2, "Category Y")]
    categories_schema = StructType([
        StructField("category_id", IntegerType(), True),
        StructField("category_name", StringType(), True)
    ])
    categories_df = spark_session.createDataFrame(categories_data, categories_schema)
    
    relations_data = [(1, 1), (1, 2), (2, 1)]
    relations_schema = StructType([
        StructField("product_id", IntegerType(), True),
        StructField("category_id", IntegerType(), True)
    ])
    relations_df = spark_session.createDataFrame(relations_data, relations_schema)

    result_df = get_full_product_category_info(products_df, categories_df, relations_df)
    result = result_df.collect()

    expected = [
        ("Product A", "Category X"),
        ("Product A", "Category Y"),
        ("Product B", "Category X"),
        ("Product C", None)
    ]
    
    assert len(result) == len(expected)
    for i, row in enumerate(result):
        assert (row.product_name, row.category_name) == expected[i]