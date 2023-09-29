# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 13:38:34 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "ROE-LI Data" sheet, skipping the first 5 rows
il_fy23_roe_li_data_raw = pd.read_excel(file_path, sheet_name=' ROE-LI Data', skiprows=5)

# New column names
new_names = ["roenum", "distid", "distname", "tot_ase", "li_per", "tot_li"]

# Rename columns
il_fy23_roe_li_data_raw.columns = new_names

