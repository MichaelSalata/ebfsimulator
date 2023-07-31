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

# Read data from the "ENROLL-ALL" sheet, skipping the first 4 rows and reading up to 927 rows
il_fy23_enroll_all_raw = pd.read_excel(file_path, sheet_name=8, skiprows=4, nrows=927)

test = il_fy23_enroll_all_raw.dropna(axis='columns')

# New column names
new_names = [
    "distid", "distname", "county", "orgtype", "greaterof", "tot_ase", "delete1", "enroll_k_3", "enroll_4_12",
    "delete2", "enroll_4_8", "enroll_9_12", "delete3", "enroll_dist_elem_pk_3", "enroll_dist_hs_9_12", "enroll_dist_unitroeslabs_pk_12",
    "delete4", "enroll_school_elem_pk_5", "enroll_school_elem_k_5", "enroll_school_middle_6_8", "enroll_school_hs_9_12",
    "delete5", "enroll_sped_pk", "enroll_k_all", "enroll_1", "enroll_2", "enroll_3", "enroll_4", "enroll_5",
    "enroll_6", "enroll_7", "enroll_8", "enroll_9", "enroll_10", "enroll_11", "enroll_12", "total"
]

# Rename columns
il_fy23_enroll_all_raw.columns = new_names

# Drop 'delete' columns
il_fy23_enroll_all_clean = il_fy23_enroll_all_raw.drop(['delete1','delete2',
                                                        'delete3','delete4',
                                                        'delete5'], axis=1)



# Remove raw dataframe
del il_fy23_enroll_all_raw
