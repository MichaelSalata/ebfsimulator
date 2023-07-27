# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 11:07:32 2023

@author: Micaelan Valesky
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ENROLL - LI - ROE" sheet, skipping the first 4 rows
il_fy23_enroll_li_roe_clean = pd.read_excel(file_path, sheet_name="ENROLL - LI - ROE", skiprows=4)

# New column names
new_names = [
    "distid", "regionalprogname", "regionalnum", "region_ase_sum", "region_li_sum", "region_li_per"
]

# Rename columns
il_fy23_enroll_li_roe_clean.columns = new_names



