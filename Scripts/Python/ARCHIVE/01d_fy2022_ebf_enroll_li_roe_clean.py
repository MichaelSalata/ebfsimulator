# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 11:07:32 2023
Updated on Tue Aug 1  14:02:39 2023

@author: Micaelan Valesky
@updated by: Chris Poulos
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "ENROLL - LI - ROE" sheet, skipping the first 4 rows
il_fy22_enroll_li_roe_clean = pd.read_excel(file_path, sheet_name="ENROLL - LI - ROE", skiprows=4)

# New column names
new_names = [
    "distid", "regionalprogname", "regionalnum", "region_ase_sum", "region_li_sum", "region_li_per"
]

# Rename columns
il_fy22_enroll_li_roe_clean.columns = new_names

# sto

il_fy22_enroll_li_roe_clean['distid'] = il_fy22_enroll_li_roe_clean['distid'].astype('str')

"""
This is a little about the data

RangeIndex: 69 entries, 0 to 68
Data columns (total 6 columns):
 #   Column            Non-Null Count  Dtype  
---  ------            --------------  -----  
 0   distid            69 non-null     object 
 1   regionalprogname  69 non-null     object 
 2   regionalnum       69 non-null     int64  
 3   region_ase_sum    69 non-null     float64
 4   region_li_sum     69 non-null     float64
 5   region_li_per     69 non-null     float64
dtypes: float64(3), int64(1), object(2)
memory usage: 3.4+ KB
"""

