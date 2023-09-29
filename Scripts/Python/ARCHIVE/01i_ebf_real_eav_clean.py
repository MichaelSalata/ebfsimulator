# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:14:14 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "REAL EAV CALC" sheet, skipping the first 5 rows and reading only 853 rows
il_fy23_real_eav_clean = pd.read_excel(file_path, sheet_name=16, skiprows=5, nrows=853)

# New column names
new_names = [
    "distid", "distname", "origeav_20", "abatements_20", "ez_abatements_20", "ptab_adj_20", "coe_20", "real_eav_20"
]

# Rename columns
il_fy23_real_eav_clean.columns = new_names

