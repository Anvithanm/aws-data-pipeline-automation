'''
This file is used to unify the schema of the data loaded from the csv file, json file and xml file [Three different data formats]
'''
from load_data import StreamingDataLoader
from unify_schema import UnifySchema
import os

def main():
    # Unified schema definition
    schema = {
        "type": str,
        "title": str,
        "director": str,
        "cast": str,
        "country": str,
        "release_year": int,
        "rating": str,
        "duration": str
    }
    
    
    # Get the current script directory
    current_dir = os.path.dirname(__file__)


    # Load datasets
    loaders = [
        ("data/netflix_titles.csv", 'csv'),
        ("data/amazon_prime_titles.csv", 'json'),
        ("data/hulu_titles.csv", 'xml')
    ]

    dataframes = []
    for file_path, file_format in loaders:
        loader = StreamingDataLoader(os.path.join(current_dir, file_path), file_format)
        dataframes.append(loader.load_data())

    # Unify schema
    unified_data = UnifySchema(dataframes, schema).unify_schema()
    print("Data unification is completed successfully")
    
    #Saving the unified data to a parquet file
    unified_data.to_parquet('output/unified_data.parquet', index=False)
    print(f"Unified data is saved to output/unified_data.parquet")
    
if __name__ == '__main__':
    main()