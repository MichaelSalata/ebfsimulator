# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:38:34 2023
Updated on Tue Aug  1 15:19:31 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "ROE-LI Data" sheet, skipping the first 5 rows
il_fy22_roe_li_data_raw = pd.read_excel(file_path, sheet_name=' ROE-LI Data', skiprows=5)

# New column names
new_names = ["roenum", "distid", "distname", "tot_ase", "li_per", "tot_li"]

# Rename columns
il_fy22_roe_li_data_raw.columns = new_names

"""

stuff about the data thing

RangeIndex: 850 entries, 0 to 849
Data columns (total 6 columns):
 #   Column    Non-Null Count  Dtype  
---  ------    --------------  -----  
 0   roenum    850 non-null    int64  
 1   distid    850 non-null    object 
 2   distname  850 non-null    object 
 3   tot_ase   850 non-null    float64
 4   li_per    850 non-null    float64
 5   tot_li    850 non-null    float64
dtypes: float64(3), int64(1), object(2)
memory usage: 40.0+ KB

"""