# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:14:14 2023
Updated on Tue Aug  1 14:48:50 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "REAL EAV CALC" sheet, skipping the first 5 rowss
il_fy22_real_eav_clean = pd.read_excel(file_path, sheet_name=16, skiprows=5)
# Removing last row (TOTALS)
il_fy22_real_eav_clean=il_fy22_real_eav_clean.head(-1)

# New column names
new_names = [
    "distid", "distname", "origeav_19", "abatements_19", "ez_abatements_19", "ptab_adj_19", "coe_19", "real_eav_19",'delete','delete'
]

# Rename columns
il_fy22_real_eav_clean.columns = new_names

il_fy22_real_eav_clean = il_fy22_real_eav_clean.drop(['delete'],
                                                             axis = 1)

"""
atadata

RangeIndex: 854 entries, 0 to 853
Data columns (total 8 columns):
 #   Column            Non-Null Count  Dtype 
---  ------            --------------  ----- 
 0   distid            853 non-null    object
 1   distname          854 non-null    object
 2   origeav_19        854 non-null    int64 
 3   abatements_19     854 non-null    int64 
 4   ez_abatements_19  854 non-null    int64 
 5   ptab_adj_19       854 non-null    int64 
 6   coe_19            854 non-null    int64 
 7   real_eav_19       854 non-null    int64 
dtypes: int64(6), object(2)
memory usage: 53.5+ KB

"""