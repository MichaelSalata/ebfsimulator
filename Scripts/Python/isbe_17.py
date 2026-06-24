'''
@ Author: Manuel Mendez
'''

import os
import json
import pandas as pd
import numpy as np

# Get the absolute path of the script
script_path = os.path.dirname(os.path.realpath(__file__))
output_dir = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'CleanData', 'Inputs', 'ISBE'))

# Specify the relative path from the JSON file
relative_path_json = os.path.normpath(os.path.join('..', '..', 'Data', 'CleanData', 'IsbeReportCardVars', 'list_vars_2017_and_earlier.json'))

def variables_list(script_path, relative_path_json):
    """
    Load variable dictionaries from a JSON file.

    Parameters:
    - script_path (str): The absolute path of the script.
    - relative_path_json (str): The relative path from the script to the JSON file.

    Returns:
    - dict: School-level variables for the long list.
    - dict: District-level variables for the long list.
    - dict: School-level variables for the short list.
    - dict: District-level variables for the short list.
    """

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

    return SCH_VARS_long, DIS_VARS_long, SCH_VARS_short, DIS_VARS_short

def generate_df(file_path, input_file_path):
    """
    Generate the dataframe using the txt file and the 
    excel with the variables names.

    Parameters:
    - file_path (str): The path to the data file.
    - input_file_path (str): The path to the headers file.

    Returns:
    - pd.DataFrame: The processed DataFrame.
    """

    # Read the text file into a DataFrame
    df = pd.read_csv(file_path, sep=';', header=None)

    # Eliminating last empty column
    df = df.iloc[:, :-1]

    # Read the Excel file into a DataFrame
    df_headers = pd.read_excel(input_file_path, header=None)

    # Combine columns to get final name of variables
    df_headers['var_name'] = np.where(
        df_headers.iloc[:, 2].notna(),
        df_headers.iloc[:, 5].astype(str) + ' ' + df_headers.iloc[:, 2].astype(str),
        df_headers.iloc[:, 5]
    )

    # Getting the column names and dropping na's
    df_headers = df_headers.iloc[:, 9].dropna()

    # Assigning column names
    df.columns = df_headers

    # Elminating leading zeros on id's
    df["SCHOOL ID (R-C-D-T-S)"] = df["SCHOOL ID (R-C-D-T-S)"].str.lstrip('0')

    # Create a new column "DISTRICT ID"
    df['DISTRICT ID'] = df['SCHOOL ID (R-C-D-T-S)'].str[:-4] + '0000'

    # Eliminating "Blank" column
    df = df.drop('Blank', axis=1)

    return df

def school_dfs(year, list_type):
    """
    Generate a DataFrame containing school-level data for a specific year and list type.

    Parameters:
    - year (int): The year for which the data is being processed
        (only last two digits).
    - list_type (str): The type of list, either 'long' or 'short'.

    Returns:
    - pd.DataFrame: The processed school-level DataFrame.
    """

    # Establish relative path
    file_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'RawData', 'ISBEReportCard', f'rc{year}.txt'))
    input_file_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'RawData', 'ISBEReportCard', f'RC{year}_layout.xlsx'))

    schools = generate_df(file_path, input_file_path)

    # Importing variabes list
    SCH_VARS_long, _, SCH_VARS_short, _ = variables_list(script_path, relative_path_json)

    # Rename variables
    if list_type == 'long':
        schools.rename(columns=SCH_VARS_long, inplace=True)

        vars_missing = [
        'type', 'enroll_disabilities_percent', 
        'hs_dropout_disabilities', 'hs_graduation_disabilities', 
        'hs_graduation_homeless', 'hs_graduation_youth_in_care'
        ]

        vars_long = [
            'site_per_pupil_exp_federal', 'site_per_pupil_exp_state_local', 
            'site_per_pupil_exp_subtotal', 'district_exp_federal', 
            'district_exp_state_local', 'district_exp_subtotal', 
            'total_exp_federal', 'total_exp_state_local', 
            'total_exp_subtotal', 'exclusions'
            ]
        
        vars_not_included = vars_missing + vars_long

        # Getting list of unique columns
        sch_vars_list = []
        for var_name in SCH_VARS_long.values():
            if var_name in sch_vars_list or var_name in vars_not_included:
                continue
            sch_vars_list.append(var_name)
    
    else: # for short list
        schools.rename(columns=SCH_VARS_short, inplace=True)

        vars_missing = [
        'type', 'enroll_disabilities_percent', 
        ]

        vars_not_included = vars_missing

        # Getting list of unique columns
        sch_vars_list = []
        for var_name in SCH_VARS_short.values():
            if var_name in sch_vars_list or var_name in vars_not_included:
                continue
            sch_vars_list.append(var_name)

    schools = schools[sch_vars_list]

    all_sch_vars = list(SCH_VARS_long.values())

    for var in vars_not_included:
        var_index = all_sch_vars.index(var)
        schools.insert(var_index, var, np.nan)

    # Filling the 'type' column
    schools['type'] = "School"
    
    # Adding the 'year' column
    schools['year'] = year

    return schools

def district_dfs(year, list_type):
    """
    Generate a DataFrame containing district-level data for a specific year and list type.

    Parameters:
    - year (int): The year for which the data is being processed
        (only last two digits).
    - list_type (str): The type of list, either 'long' or 'short'.

    Returns:
    - pd.DataFrame: The processed district-level DataFrame.
    """

    # Establish relative path
    file_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'RawData', 'ISBEReportCard', f'rc{year}.txt'))
    input_file_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'RawData', 'ISBEReportCard', f'RC{year}_layout.xlsx'))

    districts = generate_df(file_path, input_file_path)

    # Importing variabes list
    _, DIS_VARS_long, _, DIS_VARS_short = variables_list(script_path, relative_path_json)

    # Districts subset
    districts = districts.drop_duplicates(subset=['DISTRICT ID'])

    # Rename variables based on list_type
    if list_type == 'long':
        districts.rename(columns=DIS_VARS_long, inplace=True)

        # Variables to be added for long list
        vars_missing = [
            'type', 'enroll_disabilities_percent',
            'hs_dropout_disabilities', 'hs_graduation_disabilities',
            'hs_graduation_homeless', 'hs_graduation_youth_in_care'
        ]

        vars_long = [
            'site_per_pupil_exp_federal', 'site_per_pupil_exp_state_local',
            'site_per_pupil_exp_subtotal', 'district_exp_federal',
            'district_exp_state_local', 'district_exp_subtotal',
            'total_exp_federal', 'total_exp_state_local',
            'total_exp_subtotal', 'exclusions'
        ]

        vars_not_included = vars_missing + vars_long

        # Getting list of unique columns
        dis_vars_list = []
        for var_name in DIS_VARS_long.values():
            if var_name in dis_vars_list or var_name in vars_not_included:
                continue
            dis_vars_list.append(var_name)
    
    else:  # for short list
        districts.rename(columns=DIS_VARS_short, inplace=True)

        # Variables to be added for short list
        vars_missing = [
            'type', 'enroll_disabilities_percent',
        ]

        vars_not_included = vars_missing

        # Getting list of unique columns
        dis_vars_list = []
        for var_name in DIS_VARS_short.values():
            if var_name in dis_vars_list or var_name in vars_not_included:
                continue
            dis_vars_list.append(var_name)

    # Selecting relevant columns
    districts = districts[dis_vars_list]

    all_dis_vars = list(DIS_VARS_long.values())

    # Adding missing columns with NaN values
    for var in vars_not_included:
        var_index = all_dis_vars.index(var)
        districts.insert(var_index, var, np.nan)

    # Filling the 'type' column
    districts['type'] = "District"

    # Adding the 'year' column
    districts['year'] = year

    return districts

def load_and_preprocess_data(year):
    """
    Load and preprocess data for a specific year.

    Parameters:
    - year (int): The year for which the data is being processed
        (only last two years).

    Returns:
    - pd.DataFrame: School-level data for the long list.
    - pd.DataFrame: District-level data for the long list.
    - pd.DataFrame: School-level data for the short list.
    - pd.DataFrame: District-level data for the short list.
    """

    isbe_sch = {}
    isbe_dis = {}

    for list_type in ("long", "short"):
        isbe_sch[list_type] = school_dfs(year, list_type)
        isbe_dis[list_type] = district_dfs(year, list_type)
    
    isbe_dis["long"].rename(columns={'district_id': 'id'}, inplace=True)
    isbe_dis["short"].rename(columns={'district_id': 'id'}, inplace=True)
    
    return isbe_sch["long"], isbe_dis["long"], isbe_sch["short"], isbe_dis["short"]

def main():

    # Getting the paths for the csv files
    isbe_sch_long_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'CleanData', 'Inputs', 'ISBE', 'sch_long.csv'))
    isbe_dis_long_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'CleanData', 'Inputs', 'ISBE', 'dis_long.csv'))
    isbe_sch_short_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'CleanData', 'Inputs', 'ISBE', 'sch_short.csv'))
    isbe_dis_short_path = os.path.normpath(os.path.join(script_path, '..', '..', 'Data', 'CleanData', 'Inputs', 'ISBE', 'dis_short.csv'))

    # Reading the CSV files into a DataFrame
    isbe_sch_long = pd.read_csv(isbe_sch_long_path)
    isbe_dis_long = pd.read_csv(isbe_dis_long_path)
    isbe_sch_short = pd.read_csv(isbe_sch_short_path)
    isbe_dis_short = pd.read_csv(isbe_dis_short_path)

    # for year in (17): (write a range of years to add more years and indent)
    year = 17
    sch_long, dis_long, sch_short, dis_short = load_and_preprocess_data(year)

    # Concatenate the current year's data to the existing stacked data
    isbe_sch_long = pd.concat([isbe_sch_long, sch_long], ignore_index=True)
    isbe_dis_long = pd.concat([isbe_dis_long, dis_long], ignore_index=True)
    isbe_sch_short = pd.concat([isbe_sch_short, sch_short], ignore_index=True)
    isbe_dis_short = pd.concat([isbe_dis_short, dis_short], ignore_index=True)

    # Sort the dataframes by year
    isbe_sch_long = isbe_sch_long.sort_values(by=['year', 'id'])
    isbe_dis_long = isbe_dis_long.sort_values(by=['year', 'id'])
    isbe_sch_short = isbe_sch_short.sort_values(by=['year', 'id'])
    isbe_dis_short = isbe_dis_short.sort_values(by=['year', 'id'])

    # Export the updated DataFrames to the same file paths
    isbe_sch_long.to_csv(isbe_sch_long_path, index=False)
    isbe_dis_long.to_csv(isbe_dis_long_path, index=False)
    isbe_sch_short.to_csv(isbe_sch_short_path, index=False)
    isbe_dis_short.to_csv(isbe_dis_short_path, index=False)

if __name__ == "__main__":
    main()
