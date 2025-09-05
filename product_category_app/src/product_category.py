from pyspark.sql import DataFrame
from pyspark.sql.functions import col, lit
from pyspark.sql.types import StringType

def get_product_category_pairs(products_df: DataFrame, 
                              categories_df: DataFrame, 
                              relations_df: DataFrame) -> DataFrame:
    products_with_relations = products_df.join(relations_df, "product_id", "left")
    
    result_df = products_with_relations.join(categories_df, "category_id", "left") \
        .select(
            col("product_name").cast(StringType()), 
            col("category_name").cast(StringType())
        ) \
        .orderBy(col("product_name").asc(), col("category_name").asc_nulls_last())
    
    return result_df


def get_products_without_categories(products_df: DataFrame, 
                                   relations_df: DataFrame) -> DataFrame:
    return products_df.join(relations_df, "product_id", "left_anti") \
        .select(col("product_name").cast(StringType()))


def get_full_product_category_info(products_df: DataFrame,
                                  categories_df: DataFrame,
                                  relations_df: DataFrame) -> DataFrame:
    pairs_df = get_product_category_pairs(products_df, categories_df, relations_df)
    no_category_df = get_products_without_categories(products_df, relations_df)

    no_category_with_null = no_category_df.withColumn(
        "category_name", lit(None).cast(StringType())
    )

    result_df = pairs_df.unionByName(no_category_with_null)
    return result_df.orderBy(col("product_name").asc(), col("category_name").asc_nulls_last())
