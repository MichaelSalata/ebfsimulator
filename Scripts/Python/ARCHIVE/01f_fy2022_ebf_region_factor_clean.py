# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 12:15:21 2023
Updated on Tue Aug 1  14:22:04 2023

@author: Micaelan
@updater: Chris Poulos
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "REGION FACTOR" sheet, skipping the first 5 rows
il_fy22_region_factor_clean = pd.read_excel(file_path, sheet_name="REGION FACTOR", skiprows=5)

# deleting last row (TOTALS)

il_fy22_region_factor_clean=il_fy22_region_factor_clean.head(-1)

# New column names
new_names = [
    "distid", "distname", "county", "tot_ase", "countyfips", "cwi_2013", "adj_counties_num", "weight_ident",
    "orig_county_weight", "adj_county_weight", "adj_county_tot_index", "delete12", "adj_county_index_avg",
    "delete14", "adjusted_index_value", "delete16", "cwi_final", "delete18", "cwi_stateweight", "delete20",
    "region_factor_ebm"
]

# Rename columns
il_fy22_region_factor_clean.columns = new_names

# drop 'delete' columns
il_fy22_region_factor_clean = il_fy22_region_factor_clean.drop(['delete12',
                                                                'delete14',
                                                                'delete16',
                                                                'delete18',
                                                                'delete20'],
                                                               axis = 1)

""" 

A snapshot of the data

RangeIndex: 922 entries, 0 to 921
Data columns (total 16 columns):
 #   Column                Non-Null Count  Dtype  
---  ------                --------------  -----  
 0   distid                922 non-null    object 
 1   distname              922 non-null    object 
 2   county                922 non-null    object 
 3   tot_ase               922 non-null    float64
 4   countyfips            922 non-null    float64
 5   cwi_2013              922 non-null    float64
 6   adj_counties_num      922 non-null    int64  
 7   weight_ident          922 non-null    object 
 8   orig_county_weight    922 non-null    float64
 9   adj_county_weight     922 non-null    float64
 10  adj_county_tot_index  922 non-null    float64
 11  adj_county_index_avg  922 non-null    float64
 12  adjusted_index_value  922 non-null    float64
 13  cwi_final             922 non-null    float64
 14  cwi_stateweight       922 non-null    float64
 15  region_factor_ebm     922 non-null    float64
dtypes: float64(11), int64(1), object(4)
memory usage: 115.4+ KB

"""