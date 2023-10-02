# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 10:26:06 2023

@author: Micaelan Valesky
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ENROLL- LOW INCOME" sheet, skipping the first 5 rows and reading up to 927 rows
il_fy23_enroll_li_raw = pd.read_excel(file_path, sheet_name=9, skiprows=5, nrows=927)

# New column names
new_names = [
    "distid", "distname", "dhs_2019", "dhs_2020", "dhs_2021", "dhs_3yravg", "dhs_final", "delete8", "tot_ase", "li_per",
    "enroll_k_3", "enroll_k_3_li", "enroll_k_3_noli", "delete14", "enroll_4_8", "enroll_4_8_li", "enroll_4_8_noli",
    "delete18", "enroll_9_12", "enroll_9_12_li", "enroll_9_12_noli"
]

# Rename columns
il_fy23_enroll_li_raw.columns = new_names

# drop empty columns
il_fy23_enroll_li_clean = il_fy23_enroll_li_raw.drop(['delete14','delete18',
                                                      'delete8'], axis=1)

# delete raw frame
del il_fy23_enroll_li_raw



