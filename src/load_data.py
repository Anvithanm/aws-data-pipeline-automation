'''
This file is used to load the data from the csv file, json file  and xml file [Three different data formats]
Data Set Used : Media and Streaming Videos
Kaggle dataset Link : 
- https://www.kaggle.com/datasets/shivamb/netflix-shows/data
- https://www.kaggle.com/datasets/shivamb/amazon-prime-movies-and-tv-shows
- https://www.kaggle.com/datasets/shivamb/hulu-movies-and-tv-shows

Please note: All the 3 datasets were downloaded in csv format and then converted to json and xml format using the below code.
Netflix dataset is used as csv file
Amazon Prime dataset is used as json file
Hulu dataset is used as xml file
'''

# Importing the required libraries
import pandas as pd
import json
import xml.etree.ElementTree as ET
import os

class StreamingDataLoader:
    def __init__(self, file_path, file_format):
        self.file_path = file_path
        self.file_format = file_format
    
    '''
    This function is used to load the data from the csv file, json file and xml file
    '''  
    def load_data(self):
        if self.file_format == 'csv':
            return self._load_csv()
        elif self.file_format == 'json':
            return self._load_json()
        elif self.file_format == 'xml':
            return self._load_xml()
        
        
    '''
    Private function to load the data from the csv file
    '''        
    def _load_csv(self):
        return pd.read_csv(self.file_path)
    
    '''
    Private function to load the data from  the json file
    '''
    def _load_json(self):
        json_path = self._get_converted_path('.json')
        dataframe = pd.read_csv(self.file_path)
        self.convert_to_json(dataframe, json_path)
        
        with open(json_path, 'r') as f:
            data = [json.loads(line) for line in f]
        return pd.DataFrame(data)
    
    '''
    Private function to load the data from the xml file
    '''
    def _load_xml(self):
        xml_path = self._get_converted_path('.xml')
        dataframe = pd.read_csv(self.file_path)
        self.convert_to_xml(dataframe, xml_path)
        
        tree = ET.parse(xml_path)
        root = tree.getroot()
        data = [{child.tag: child.text for child in item} for item in root]
        return pd.DataFrame(data)
    
    def _get_converted_path(self, new_extension):
        base, _ = os.path.splitext(self.file_path)
        return f"{base}{new_extension}"
    
    '''
    This function is used to convert the data to JSON format
    '''
    def convert_to_json(self, dataframe, output_file):
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        dataframe.to_json(output_file, orient='records', lines=True)
        print(f"Data successfully converted to JSON and saved to {output_file}")
        
    '''
    This function is used to convert the data to XML format
    '''
    def convert_to_xml(self, dataframe, output_file):
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        root = ET.Element("Root")
        for _, row in dataframe.iterrows():
            item = ET.SubElement(root, "Item")
            for col in dataframe.columns:
                child = ET.SubElement(item, col)
                child.text = str(row[col])
        tree = ET.ElementTree(root)
        tree.write(output_file)
        print(f"Data successfully converted to XML and saved to {output_file}")