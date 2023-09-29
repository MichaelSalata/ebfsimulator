# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 10:26:06 2023
Updated on Tue Aug 1  13:54:07 2023

@author: Micaelan Valesky
@updated by: Chris Poulos
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\RawData\EBF_fy2022_FullCalcRevised_2023-07-28.xlsx"
path = r"C:\Users\cdpou\Documents\GitHub\ebfsimulator\CleanData\Inputs"

# Read data from the "ENROLL-ALL" sheet, skipping the first 4 rows. Removing nrow will retreive the last row with data
il_fy22_enroll_li_raw = pd.read_excel(file_path, sheet_name=9, skiprows=5)

# deleting last row (TOTALS).

il_fy22_enroll_li_raw = il_fy22_enroll_li_raw.head(-1)

# New column names
new_names = [
    "distid", "distname", "dhs_2018", "dhs_2019", "dhs_2020", "dhs_3yravg", "dhs_final", "delete8", "tot_ase", "li_per",
    "enroll_k_3", "enroll_k_3_li", "enroll_k_3_noli", "delete14", "enroll_4_8", "enroll_4_8_li", "enroll_4_8_noli",
    "delete18", "enroll_9_12", "enroll_9_12_li", "enroll_9_12_noli"
]

# Rename columns
il_fy22_enroll_li_raw.columns = new_names

# drop empty columns
il_fy22_enroll_li_clean = il_fy22_enroll_li_raw.drop(['delete14','delete18',
                                                      'delete8'], axis=1)

"""

Info on dataframe

RangeIndex: 922 entries, 0 to 921
Data columns (total 18 columns):
 #   Column            Non-Null Count  Dtype  
---  ------            --------------  -----  
 0   distid            922 non-null    object 
 1   distname          922 non-null    object 
 2   dhs_2019          853 non-null    float64
 3   dhs_2020          853 non-null    float64
 4   dhs_2021          920 non-null    float64
 5   dhs_3yravg        922 non-null    float64
 6   dhs_final         922 non-null    float64
 7   tot_ase           922 non-null    float64
 8   li_per            922 non-null    float64
 9   enroll_k_3        922 non-null    float64
 10  enroll_k_3_li     922 non-null    float64
 11  enroll_k_3_noli   922 non-null    float64
 12  enroll_4_8        922 non-null    float64
 13  enroll_4_8_li     922 non-null    float64
 14  enroll_4_8_noli   922 non-null    float64
 15  enroll_9_12       922 non-null    float64
 16  enroll_9_12_li    922 non-null    float64
 17  enroll_9_12_noli  922 non-null    float64
dtypes: float64(16), object(2)
memory usage: 129.8+ KB

"""

# delete raw frame
del il_fy22_enroll_li_raw



