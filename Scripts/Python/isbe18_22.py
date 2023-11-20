'''
@ Author: Manuel Mendez
'''

import pandas as pd
import numpy as np
import os
import json

# Specify the relative path for the JSON file
relative_path_json = "../../Data/CleanData/IsbeReportCardVars/list_vars.json"

# Get the absolute path of the script
script_path = os.path.dirname(os.path.abspath(__file__))

# Combine the script path and the relative path to get the full path
json_file_path = os.path.join(script_path, relative_path_json)

# Load the data from the JSON file
with open(json_file_path, "r") as json_file:
    data = json.load(json_file)

# Load SCH_VARS and DIS_VARS
SCH_VARS_long = data["SCH_VARS_long"]
DIS_VARS_long = data["DIS_VARS_long"]
SCH_VARS_short = data["SCH_VARS_short"]
DIS_VARS_short = data["DIS_VARS_short"]

# Define a function to load and preprocess the data for a single year
def load_and_preprocess_data(year, list_type):

    # Specify the relative path for the Excel file
    relative_path = f"../../Data/RawData/ISBEReportCard/ISBE_IRC_{year}.xlsx"
    
    # Combine the script path and the relative path to get the full file path
    file_path = os.path.join(script_path, relative_path)

    # Load data for the year
    isbe_gen = pd.read_excel(file_path, sheet_name="General")

    if (year == 18 or year == 19):
        isbe_fin = pd.read_excel(file_path, sheet_name="Financial")
    else:
        isbe_fin = pd.read_excel(file_path, sheet_name="Finance")
    
    if list_type == "long":
        # Rename variables in isbe_gen based on sch_vars
        isbe_gen.rename(columns=SCH_VARS_long, inplace=True)

        # Getting list of unique columns
        sch_vars_list = []
        for var_name in SCH_VARS_long.values():
            if var_name in sch_vars_list:
                continue
            sch_vars_list.append(var_name)
    
    if list_type == "short":
        # Rename variables in isbe_gen based on sch_vars
        isbe_gen.rename(columns=SCH_VARS_short, inplace=True)

        # Getting list of unique columns
        sch_vars_list = []
        for var_name in SCH_VARS_short.values():
            if var_name in sch_vars_list:
                continue
            sch_vars_list.append(var_name)

    # Ensure the column "enroll_disabilities_percent" exists in the DataFrame (in 2018 it does not exist)
    if "enroll_disabilities_percent" not in isbe_gen.columns:
        # Add the column with NaN values in the desired position
        disabilities_index = sch_vars_list.index("enroll_disabilities_percent")
        isbe_gen.insert(disabilities_index, "enroll_disabilities_percent", np.nan)

    if list_type == "long":
        if "hs_dropout_disabilities" not in isbe_gen.columns:
            # Add the column with NaN values in the desired position
            disabilities_dropout_index = sch_vars_list.index("hs_dropout_disabilities")
            isbe_gen.insert(disabilities_dropout_index, "hs_dropout_disabilities", np.nan)
        
        if "hs_graduation_iep" not in isbe_gen.columns:
            # Add the column with NaN values in the desired position
            iep_graduation_index = sch_vars_list.index("hs_graduation_iep")
            isbe_gen.insert(iep_graduation_index, "hs_graduation_iep", np.nan)
        
        if "hs_graduation_homeless" not in isbe_gen.columns:
            # Add the column with NaN values in the desired position
            homeless_graduation_index = sch_vars_list.index("hs_graduation_homeless")
            isbe_gen.insert(homeless_graduation_index, "hs_graduation_homeless", np.nan)
        
        if "hs_graduation_migrant" not in isbe_gen.columns:
            # Add the column with NaN values in the desired position
            migrant_graduation_index = sch_vars_list.index("hs_graduation_migrant")
            isbe_gen.insert(migrant_graduation_index, "hs_graduation_migrant", np.nan)

        if "hs_graduation_youth_in_care" not in isbe_gen.columns:
            # Add the column with NaN values in the desired position
            youth_graduation_index = sch_vars_list.index("hs_graduation_youth_in_care")
            isbe_gen.insert(youth_graduation_index, "hs_graduation_youth_in_care", np.nan)

    if list_type == "long":
        # Rename variables in isbe_fin based on dis_vars
        isbe_fin.rename(columns=DIS_VARS_long, inplace=True)

        # Getting list of unique columns
        dis_vars_list = []
        for var_name in DIS_VARS_long.values():
            if var_name in dis_vars_list:
                continue
            dis_vars_list.append(var_name)

        # adding blank columns for missing data in 2018
        if year == 18:
            vars_not_2018 = [
                'site_per_pupil_exp_federal', 'site_per_pupil_exp_state_local', 
                'site_per_pupil_exp_subtotal', 'district_exp_federal', 
                'district_exp_state_local', 'district_exp_subtotal', 
                'total_exp_federal', 'total_exp_state_local', 
                'total_exp_subtotal', 'exclusions'
                ]
            
            for var in vars_not_2018:
                var_index = dis_vars_list.index(var)
                isbe_fin.insert(var_index, var, np.nan)
        
    if list_type == "short":
        # Rename variables in isbe_fin based on dis_vars
        isbe_fin.rename(columns=DIS_VARS_short, inplace=True)

        # Getting list of unique columns
        dis_vars_list = []
        for var_name in DIS_VARS_short.values():
            if var_name in dis_vars_list:
                continue
            dis_vars_list.append(var_name)

    # Drop columns that are not in dis_vars, temporary second half of district data
    isbe_dis_temp = isbe_fin[dis_vars_list]

    # Drop columns that are not in sch_vars
    isbe_sch = isbe_gen[sch_vars_list]

    if list_type == "long":
         # Creating financial info available for schools
        isbe_sch_temp = isbe_dis_temp.iloc[:, :10]

    # Create the district dataset using the school one and eliminating School Name and School Type
    isbe_dis = isbe_sch.drop(columns=["sch_name", "sch_type"])
    isbe_dis = isbe_dis.loc[isbe_dis["type"] == "District", :] # only keeping district rows

    # Limitting school dataset to only schools
    isbe_sch = isbe_sch[isbe_sch["type"] == "School"]
    if list_type == "long":
        isbe_sch = pd.merge(isbe_sch, isbe_sch_temp, on="id", how="left")

    # Getting final district dataset
    isbe_dis = pd.merge(isbe_dis, isbe_dis_temp, on="id", how="left")

    # Add a "Year" column to track the year
    isbe_sch['year'] = year
    isbe_dis['year'] = year

    return isbe_sch, isbe_dis

def main():
    
    # Relative path for saving CSV files
    relative_path = "../../Data/CleanData/Inputs/ISBE/"

    for list_type in ("long", "short"):
        # Create empty DataFrames to store the stacked data
        all_sch_data = pd.DataFrame()
        all_dis_data = pd.DataFrame()

        for year in range(18, 23):
            isbe_sch, isbe_dis = load_and_preprocess_data(year, list_type)

            # Concatenate the current year's data to the existing stacked data
            all_sch_data = pd.concat([all_sch_data, isbe_sch], ignore_index=True)
            all_dis_data = pd.concat([all_dis_data, isbe_dis], ignore_index=True)

        # Combine the script path and the relative path to get the full path
        save_path_sch = os.path.join(script_path, f"{relative_path}sch_{list_type}.csv")
        save_path_dis = os.path.join(script_path, f"{relative_path}dis_{list_type}.csv")

        # Save the stacked school and district datasets to a single CSV file for each type
        all_sch_data.to_csv(save_path_sch, index=False)
        all_dis_data.to_csv(save_path_dis, index=False)

if __name__ == "__main__":
    main()
