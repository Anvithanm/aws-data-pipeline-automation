'''
This file is used to unify the schema of the data loaded from the csv file, json file and xml file [Three different data formats]
'''

# Importing the required libraries
import pandas as pd

class UnifySchema:
    def __init__(self, data, schema):
        self.data = data
        self.schema = schema
        
    '''
    This function is used to unify the schema of the data loaded from the csv file, json file and xml file

    Unify dataframes into a common schema.

    Parameters:
    - dataframes: List of pandas DataFrames
    - schema: Dictionary defining the unified schema

    Returns:
    - Unified DataFrame
    '''
    def unify_schema(self):
        unified_data = pd.concat([df.reindex(columns=self.schema.keys(), fill_value=None).astype(self.schema) for df in self.data], ignore_index=True)
        return unified_data