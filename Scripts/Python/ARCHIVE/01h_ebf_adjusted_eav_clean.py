# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:08:56 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ADJUSTED_EAV" sheet, skipping the first 5 rows and reading only 851 rows
il_fy23_adjusted_eav_clean = pd.read_excel(file_path, sheet_name="ADJUSTED_EAV", skiprows=5, nrows=851)

# New column names
new_names = [
    "distid", "distname", "delete3", "adjeav_fy22", "previousyear_eav", "delete6", "realeav_18",
    "realeav_19", "realeav_20", "delete10", "average_adj_eav_condtest1", "delete12", "change_2020v2019",
    "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjsuted_forebf",
    "final_eav"
]

# Rename columns
il_fy23_adjusted_eav_clean.columns = new_names

# drop 'delete' columns
il_fy23_adjusted_eav_clean = il_fy23_adjusted_eav_clean.drop(['delete3',
                                                              'delete6',
                                                              'delete10',
                                                              'delete12'],
                                                             axis = 1)
