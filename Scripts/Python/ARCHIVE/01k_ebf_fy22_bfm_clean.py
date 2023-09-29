# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:32:20 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "FY 21 BFM" sheet, skipping the first 5 rows and reading only 927 rows
il_fy23_bfm_fy22_clean = pd.read_excel(file_path, sheet_name="FY 22 BFM", skiprows=5, nrows=927)

# drop stupid spacer columns
il_fy23_bfm_fy22_clean = il_fy23_bfm_fy22_clean.drop(columns=['Unnamed: 6',
                                                              'Unnamed: 8'],
                                                     axis = 1)

# New column names
new_names = [
    "distid", "distname", "final_tierfunding_fy22", "bfm_fy22_hh", "fy22_prop_tax_relief",
    "ebf_corrections_fy22", "total_bfm_fy22", "orgtype"
]

# Rename columns
il_fy23_bfm_fy22_clean.columns = new_names

