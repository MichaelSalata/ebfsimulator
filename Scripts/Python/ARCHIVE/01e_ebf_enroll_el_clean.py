# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.

Author: MV Gasperich
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ENROLL - EL" sheet, skipping the first 5 rows
il_fy23_enroll_el_raw = pd.read_excel(file_path, sheet_name="ENROLL - EL", skiprows=5)

#drop total row
il_fy23_enroll_el_raw = il_fy23_enroll_el_raw.drop(927)

# New column names
new_names = [
    "distid", "distname", "el_2020", "el_2021", "el_2022", "delete6", "el_3yravg", "delete8", "el_final", "selected"
]

# Rename columns
il_fy23_enroll_el_raw.columns = new_names

# drop 'delete' columns
il_fy23_enroll_el_raw = il_fy23_enroll_el_raw.drop(['delete6', 'delete8'],
                                                   axis = 1)
