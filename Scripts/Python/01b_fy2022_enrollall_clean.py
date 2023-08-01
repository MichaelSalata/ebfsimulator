# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 10:04:06 2023
Updated on Fri Jul 28 12:06:58 2023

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
il_fy22_enroll_all_raw = pd.read_excel(file_path, sheet_name=8, skiprows=4)

# deleting last row (TOTALS).

il_fy22_enroll_all_raw = il_fy22_enroll_all_raw.head(-1)

# New column names
new_names = [
    "distid", "distname", "county", "orgtype", "greaterof", "tot_ase", "delete1", "enroll_k_3", "enroll_4_12",
    "delete2", "enroll_4_8", "enroll_9_12", "delete3", "enroll_dist_elem_pk_3", "enroll_dist_hs_9_12", "enroll_dist_unitroeslabs_pk_12",
    "delete4", "enroll_school_elem_pk_5", "enroll_school_elem_k_5", "enroll_school_middle_6_8", "enroll_school_hs_9_12",
    "delete5", "enroll_sped_pk", "enroll_k_all", "enroll_1", "enroll_2", "enroll_3", "enroll_4", "enroll_5",
    "enroll_6", "enroll_7", "enroll_8", "enroll_9", "enroll_10", "enroll_11", "enroll_12", "total","delete","delete","delete"
]

# Rename columns
il_fy22_enroll_all_raw.columns = new_names

# Drop 'delete' columns
il_fy22_enroll_all_clean = il_fy22_enroll_all_raw.drop(['delete1','delete2',
                                                        'delete3','delete4',
                                                        'delete5','delete'], axis=1)

"""

# About the data

RangeIndex: 922 entries, 0 to 921
Data columns (total 32 columns):
 #   Column                          Non-Null Count  Dtype  
---  ------                          --------------  -----  
 0   distid                          922 non-null    object 
 1   distname                        922 non-null    object 
 2   county                          922 non-null    object 
 3   orgtype                         922 non-null    object 
 4   greaterof                       922 non-null    object 
 5   tot_ase                         922 non-null    float64
 6   enroll_k_3                      922 non-null    float64
 7   enroll_4_12                     922 non-null    float64
 8   enroll_4_8                      922 non-null    float64
 9   enroll_9_12                     922 non-null    float64
 10  enroll_dist_elem_pk_3           922 non-null    float64
 11  enroll_dist_hs_9_12             922 non-null    float64
 12  enroll_dist_unitroeslabs_pk_12  922 non-null    float64
 13  enroll_school_elem_pk_5         922 non-null    float64
 14  enroll_school_elem_k_5          922 non-null    float64
 15  enroll_school_middle_6_8        922 non-null    float64
 16  enroll_school_hs_9_12           922 non-null    float64
 17  enroll_sped_pk                  922 non-null    float64
 18  enroll_k_all                    922 non-null    float64
 19  enroll_1                        922 non-null    float64
 20  enroll_2                        922 non-null    float64
 21  enroll_3                        922 non-null    float64
 22  enroll_4                        922 non-null    float64
 23  enroll_5                        922 non-null    float64
 24  enroll_6                        922 non-null    float64
 25  enroll_7                        922 non-null    float64
 26  enroll_8                        922 non-null    float64
 27  enroll_9                        922 non-null    float64
 28  enroll_10                       922 non-null    float64
 29  enroll_11                       922 non-null    float64
 30  enroll_12                       922 non-null    float64
 31  total                           922 non-null    float64
"""

# Remove raw dataframe
del il_fy22_enroll_all_raw
