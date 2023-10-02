# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:32:20 2023
Updated on Tue Aug  1 15:11:54 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "FY 21 BFM" sheet, skipping the first 5 rows
il_fy22_bfm_fy22_clean = pd.read_excel(file_path, sheet_name="FY 21 BFM", skiprows=5)
# delete last row
il_fy22_bfm_fy22_clean = il_fy22_bfm_fy22_clean.head(-1)
# drop stupid spacer columns
il_fy22_bfm_fy22_clean = il_fy22_bfm_fy22_clean.drop(columns=['Unnamed: 6',
                                                              'Unnamed: 8',
                                                              'Unnamed: 10'],
                                                     axis = 1)

# New column names
new_names = [
    "distid", "distname", "final_tierfunding_fy21", "bfm_fy21_hh", "fy21_district_intervention_funds",
    "ebf_corrections_fy21", "total_bfm_fy21", "orgtype",'fy21_totalstatecontributioncorrection'
]

# Rename columns
il_fy22_bfm_fy22_clean.columns = new_names

"""
D@t@

RangeIndex: 922 entries, 0 to 921
Data columns (total 9 columns):
 #   Column                                 Non-Null Count  Dtype  
---  ------                                 --------------  -----  
 0   distid                                 922 non-null    object 
 1   distname                               922 non-null    object 
 2   final_tierfunding_fy21                 922 non-null    int64  
 3   bfm_fy21_hh                            922 non-null    float64
 4   fy21_district_intervention_funds       2 non-null      float64
 5   ebf_corrections_fy21                   0 non-null      float64
 6   total_bfm_fy21                         922 non-null    float64
 7   orgtype                                922 non-null    object 
 8   fy21_totalstatecontributioncorrection  922 non-null    float64
dtypes: float64(5), int64(1), object(3)
memory usage: 65.0+ KB

"""