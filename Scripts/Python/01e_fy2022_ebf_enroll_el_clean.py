# -*- coding: utf-8 -*-
"""

Author: MV Gasperich
Updater: Chris P

"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"
# Read data from the "ENROLL - EL" sheet, skipping the first 5 rows
il_fy22_enroll_el_raw = pd.read_excel(file_path, sheet_name="ENROLL - EL", skiprows=5)

#drop total row
il_fy22_enroll_el_raw = il_fy22_enroll_el_raw.head(-1)

# New column names
new_names = [
    "distid", "distname", "el_2020", "el_2021", "el_2022", "delete6", "el_3yravg", "delete8", "el_final", "selected"
]

# Rename columns
il_fy22_enroll_el_raw.columns = new_names

# drop 'delete' columns
il_fy22_enroll_el_raw = il_fy22_enroll_el_raw.drop(['delete6', 'delete8'],
                                                   axis = 1)
"""
Data!

RangeIndex: 922 entries, 0 to 921
Data columns (total 8 columns):
 #   Column     Non-Null Count  Dtype  
---  ------     --------------  -----  
 0   distid     922 non-null    object 
 1   distname   922 non-null    object 
 2   el_2020    922 non-null    float64
 3   el_2021    922 non-null    float64
 4   el_2022    922 non-null    float64
 5   el_3yravg  922 non-null    float64
 6   el_final   922 non-null    float64
 7   selected   922 non-null    object 
dtypes: float64(5), object(3)
memory usage: 57.8+ KB

"""