'''
Assignment2
Submitted by Anvitha Hiriadka
Date: 01/23/2025

Unit tests for the source code
Dataset used: Disney Plus Titles
Kaggle dataset link: https://www.kaggle.com/datasets/shivamb/disney-movies-and-tv-shows
Please Note : The dataset is divided into 3 different files - csv, json and xml and loaded .
'''

import unittest
import os
# Add the 'src' folder to the Python path
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from load_data import StreamingDataLoader
from unify_schema import UnifySchema
import pandas as pd
import shutil

class TestDataLoading(unittest.TestCase):
    #Setup method to load the data from the csv, json and xml files
    @classmethod
    def setUpClass(cls):
        # Unified schema definition
        cls.schema = {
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
            
        # Paths to the datasets
        cls.csv_path = "test_data/disney_plus_titles.csv"
        cls.csv_path2 = "test_data/disney_plus_titles2.csv"
        cls.csv_path3 = "test_data/disney_plus_titles3.csv"
        

        # Load data using the StreamingDataLoader
        cls.csv_loader = StreamingDataLoader(os.path.join(current_dir, cls.csv_path), 'csv')
        cls.json_loader = StreamingDataLoader(os.path.join(current_dir, cls.csv_path2), 'json')
        cls.xml_loader = StreamingDataLoader(os.path.join(current_dir, cls.csv_path3), 'xml')
        
        # Load data
        try:
            cls.csv_data = cls.csv_loader.load_data()
            cls.json_data = cls.json_loader.load_data()
            cls.xml_data = cls.xml_loader.load_data()
        except Exception as e:
            print(f"Error loading datasets: {e}")
            
        cls.dataframes = []
        cls.dataframes.append(cls.csv_data)
        cls.dataframes.append(cls.json_data)
        cls.dataframes.append(cls.xml_data)
        
    @classmethod
    def tearDownClass(cls):
        # Remove converted files as part of cleanup
        for ext in ['.json', '.xml']:
            converted_file = os.path.splitext(cls.csv_path2)[0] + ext
            if os.path.exists(converted_file):
                os.remove(converted_file)
            converted_file = os.path.splitext(cls.csv_path3)[0] + ext
            if os.path.exists(converted_file):
                os.remove(converted_file)
               
    def test_load_csv(self):
        #Assertions
        self.assertFalse(self.csv_data.empty, "CSV Data is not loaded")
        self.assertEqual("title", self.csv_data.columns[2], "CSV DATA does not have the expected column")
        
    #Test case for loading json file  
    def test_load_json(self):
        #Assertions
        self.assertFalse(self.json_data.empty, "JSON Data is not loaded")
        self.assertEqual("title", self.json_data.columns[2], "JSON DATA does not have the expected column")
        
    #Test case for loading xml file    
    def test_load_xml(self):
        #Assertions
        self.assertFalse(self.xml_data.empty, "XML Data is not loaded")
        self.assertEqual("title", self.xml_data.columns[2], "XML DATA does not have the expected column")
        
    
    #Test Case for data unification
    def test_unify_data(self):
        # Unify schema
        unified_data = UnifySchema(self.dataframes, self.schema).unify_schema()
        
        #Assertions
        #Ensuring that the resultant dataframe contains all the columns from the schema
        self.assertEqual(len(self.schema.keys()), len(unified_data.columns), "Unified data does not have the expected columns")
    
    #Test case for validating the final data record count after unification
    def test_data_record_count(self):
        # Calculate record counts for each dataset
        csv_records = len(self.csv_data)
        json_records = len(self.json_data)
        xml_records = len(self.xml_data)
        
        # Sum of individual record counts
        total_input_records = csv_records + json_records + xml_records
        
        # Unify the datasets
        unified_data = UnifySchema([self.csv_data, self.json_data, self.xml_data], self.schema).unify_schema()
        
        # Check that the total records in the unified dataset match the sum of the input records
        unified_records = len(unified_data)
        self.assertEqual(
            unified_records, total_input_records,
            f"Unified record count ({unified_records}) should match the sum of input record counts ({total_input_records}).")
        
    #Test Case for validating the saving of unified data to a parquet file
    def test_save_unified_data(self):
        # Unify schema
        unified_data = UnifySchema([self.csv_data, self.json_data, self.xml_data], self.schema).unify_schema()
        
        # Save the unified data to a Parquet file
        output_path = 'output/test_unified_data.parquet'
        unified_data.to_parquet(output_path, index=False)
        
        # Check if the file was saved
        self.assertTrue(os.path.exists('output/test_unified_data.parquet'), "Unified data was not saved to parquet file")
        
        # Ensure the file was saved successfully
        self.assertTrue(os.path.exists(output_path), "Unified data file was not saved correctly.")
        
        # Check if it's a valid Parquet file
        try:
            df = pd.read_parquet(output_path)
        except Exception as e:
            self.fail(f"Failed to read the saved Parquet file: {e}")
        
        # Ensure the saved data matches the unified dataset
        self.assertEqual(
            len(df), len(unified_data),
            "The number of records in the saved Parquet file should match the unified dataset."
        )
        
if __name__ == "__main__":
    unittest.main()

        