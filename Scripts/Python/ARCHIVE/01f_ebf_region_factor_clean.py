# -*- coding: utf-8 -*-
"""
Created on Tue Jul 25 12:15:21 2023

@author: Micaelan
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information\EBFUnlocked_2023-07-20.xlsx"
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs"
# Read data from the "REGION FACTOR" sheet, skipping the first 5 rows
il_fy23_region_factor_clean = pd.read_excel(file_path, sheet_name="REGION FACTOR", skiprows=5)


# New column names
new_names = [
    "distid", "distname", "county", "tot_ase", "countyfips", "cwi_2013", "adj_counties_num", "weight_ident",
    "orig_county_weight", "adj_county_weight", "adj_county_tot_index", "delete12", "adj_county_index_avg",
    "delete14", "adjusted_index_value", "delete16", "cwi_final", "delete18", "cwi_stateweight", "delete20",
    "region_factor_ebm"
]

# Rename columns
il_fy23_region_factor_clean.columns = new_names

# drop 'delete' columns
il_fy23_region_factor_clean = il_fy23_region_factor_clean.drop(['delete12',
                                                                'delete14',
                                                                'delete16',
                                                                'delete18',
                                                                'delete20'],
                                                               axis = 1)

il_fy23_region_factor_clean = il_fy23_region_factor_clean.drop(927)
