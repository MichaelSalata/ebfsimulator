# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:20:04 2023
Updated on Tue Aug  1 15:04:46 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "PTELL EAV CALC" sheet, skipping the first 5 rows
il_fy22_ptell_eav_clean = pd.read_excel(file_path, sheet_name=17, skiprows=5)
#Delete last row (TOTALS)
il_fy22_ptell_eav_clean=il_fy22_ptell_eav_clean.head(-1)

#drop last column

il_fy22_ptell_eav_clean = il_fy22_ptell_eav_clean.iloc[:,:-1]

# New column names
new_names = [
    "distid", "distname", "nonptell", "origeav_20", "limitingrate_20", "origeav_19", "orig_otr_19", "ptell_ratio_20",
    "eav_fy22", "appeal_board_abatements", "nuprop_20", "rectif_20", "annex_20", "detach_20", "real_eav_20", "ptell_eav_20",
    "eav_type"
]

# Rename columns
il_fy22_ptell_eav_clean.columns = new_names

"""

look at THIS data!

RangeIndex: 851 entries, 0 to 850
Data columns (total 17 columns):
 #   Column                   Non-Null Count  Dtype  
---  ------                   --------------  -----  
 0   distid                   851 non-null    object 
 1   distname                 851 non-null    object 
 2   nonptell                 851 non-null    int64  
 3   origeav_20               851 non-null    int64  
 4   limitingrate_20          851 non-null    float64
 5   origeav_19               851 non-null    int64  
 6   orig_otr_19              851 non-null    float64
 7   ptell_ratio_20           458 non-null    float64
 8   eav_fy22                 851 non-null    int64  
 9   appeal_board_abatements  851 non-null    int64  
 10  nuprop_20                851 non-null    int64  
 11  rectif_20                851 non-null    int64  
 12  annex_20                 851 non-null    int64  
 13  detach_20                851 non-null    int64  
 14  real_eav_20              851 non-null    int64  
 15  ptell_eav_20             851 non-null    int64  
 16  eav_type                 458 non-null    object 
dtypes: float64(3), int64(11), object(3)
memory usage: 113.1+ KB

"""

