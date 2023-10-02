# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:20:04 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "PTELL EAV CALC" sheet, skipping the first 5 rows and reading only 851 rows
il_fy23_ptell_eav_clean = pd.read_excel(file_path, sheet_name=17, skiprows=5, nrows=851)

#drop last column

il_fy23_ptell_eav_clean = il_fy23_ptell_eav_clean.iloc[:,:-1]
# New column names
new_names = [
    "distid", "distname", "nonptell", "origeav_20", "limitingrate_20", "origeav_19", "orig_otr_19", "ptell_ratio_20",
    "eav_fy22", "appeal_board_abatements", "nuprop_20", "rectif_20", "annex_20", "detach_20", "real_eav_20", "ptell_eav_20",
    "eav_type"
]

# Rename columns
il_fy23_ptell_eav_clean.columns = new_names


