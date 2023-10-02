# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:08:56 2023
Updated on Tue Aug  1 14:43:10 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"

# Read data from the "ADJUSTED_EAV" sheet, skipping the first 5 rows
il_fy22_adjusted_eav_clean = pd.read_excel(file_path, sheet_name="ADJUSTED_EAV", skiprows=5)
# Delete last row (TOTALS)
il_fy22_adjusted_eav_clean= il_fy22_adjusted_eav_clean.head(-1)
# New column names
new_names = [
    "distid", "distname", "delete3", "adjeav_fy21", "previousyear_eav", "delete6", "realeav_17",
    "realeav_18", "realeav_19", "delete10", "average_adj_eav_condtest1", "delete12", "change_2019v2018",
    "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjsuted_forebf",
    "final_eav"
]

# Rename columns
il_fy22_adjusted_eav_clean.columns = new_names

# drop 'delete' columns
il_fy22_adjusted_eav_clean = il_fy22_adjusted_eav_clean.drop(['delete3',
                                                              'delete6',
                                                              'delete10',
                                                              'delete12'],
                                                             axis = 1)
"""

This is a story about a data set who cried a river and drowned the whole world, tho it looks so sad in data frames I absolutely love it, when it smiles

RangeIndex: 851 entries, 0 to 850
Data columns (total 15 columns):
 #   Column                     Non-Null Count  Dtype  
---  ------                     --------------  -----  
 0   distid                     851 non-null    object 
 1   distname                   851 non-null    object 
 2   adjeav_fy21                851 non-null    int64  
 3   previousyear_eav           851 non-null    int64  
 4   realeav_17                 851 non-null    int64  
 5   realeav_18                 851 non-null    int64  
 6   realeav_29                 851 non-null    int64  
 7   average_adj_eav_condtest1  851 non-null    int64  
 8   change_2019v2018           851 non-null    float64
 9   decrease_10per_or_greater  851 non-null    int64  
 10  step1_adjusted             851 non-null    int64  
 11  step2_ptell                851 non-null    int64  
 12  eav_selected               458 non-null    object 
 13  step3_adjsuted_forebf      851 non-null    int64  
 14  final_eav                  851 non-null    object 
dtypes: float64(1), int64(10), object(4)
memory usage: 99.9+ KB

""" 