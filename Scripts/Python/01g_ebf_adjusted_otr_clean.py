# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 12:59:25 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ADJUSTED OTR" sheet, skipping the first 5 rows and reading only 851 rows
il_fy23_adjusted_otr_clean = pd.read_excel(file_path, sheet_name="ADJUSTED OTR ", skiprows=5, nrows=851)


# New column names
new_names = [
    "distid", "distname", "ty_2020_otr", "real_eav_2020", "delete5", "exp_transpo_fy2021", "delete7",
    "rev_transpo_fy2021", "delete9", "tranporate", "revsurplus", "ty_2020_adjusted_otr", "delete13",
    "otr_finaladjusted_2020", "otr_final"
]

# Rename columns
il_fy23_adjusted_otr_clean.columns = new_names

# drop 'delete' columns
il_fy23_adjusted_otr_clean = il_fy23_adjusted_otr_clean.drop(['delete5',
                                                              'delete7',
                                                              'delete9',
                                                              'delete13'],
                                                             axis = 1)

