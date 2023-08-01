# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 12:59:25 2023
Updated on Tue Aug  1 14:28:14 2023

@author: Micaelan
@updater: Chris
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"

# Read data from the "ADJUSTED OTR" sheet, skipping the first 5 rows

il_fy22_adjusted_otr_clean = pd.read_excel(file_path, sheet_name="ADJUSTED OTR ", skiprows=5)

# Removing last row (TOTALS)

il_fy22_adjusted_otr_clean = il_fy22_adjusted_otr_clean.head(-1)


# New column names
new_names = [
    "distid", "distname", "ty_2019_otr", "real_eav_2019", "delete5", "exp_transpo_fy2020", "delete7",
    "rev_transpo_fy2020", "delete9", "tranporate", "revsurplus", "ty_2019_adjusted_otr", "delete13",
    "otr_finaladjusted_2019", "otr_final"
]

# Rename columns
il_fy22_adjusted_otr_clean.columns = new_names

# drop 'delete' columns
il_fy22_adjusted_otr_clean = il_fy22_adjusted_otr_clean.drop(['delete5',
                                                              'delete7',
                                                              'delete9',
                                                              'delete13'],
                                                             axis = 1)

"""

A portrait of the data

RangeIndex: 851 entries, 0 to 850
Data columns (total 11 columns):
 #   Column                  Non-Null Count  Dtype  
---  ------                  --------------  -----  
 0   distid                  851 non-null    object 
 1   distname                851 non-null    object 
 2   ty_2019_otr             851 non-null    float64
 3   real_eav_2019           851 non-null    int64  
 4   exp_transpo_fy2020      851 non-null    float64
 5   rev_transpo_fy2020      851 non-null    float64
 6   tranporate              851 non-null    float64
 7   revsurplus              851 non-null    int64  
 8   ty_2019_adjusted_otr    851 non-null    float64
 9   otr_finaladjusted_2019  851 non-null    float64
 10  otr_final               851 non-null    float64
dtypes: float64(7), int64(2), object(2)
memory usage: 73.3+ KB

"""