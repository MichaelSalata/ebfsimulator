'''
@ Author: Manuel Mendez
'''

import pandas as pd
import numpy as np
from pathlib import Path

# here = Path(__file__).parents[]
# my_path = here / "

# Define the original variable names
SCH_VARS = {
"RCDTS": "id",
"Type": "type",
"School Name": "sch_name",
"District": "district", 
"City": "city",
"County": "county",
"District Type": "dis_type",
"District Size": "dis_size",
"School Type": "sch_type",
"# Student Enrollment": "tot_enroll",
"% Student Enrollment - White": "enroll_white_percent",
"% Student Enrollment - Black or African American": "enroll_black_percent",
"% Student Enrollment - Hispanic or Latino": "enroll_hispanic_percent",
"% Student Enrollment - Asian": "enroll_asian_percent",
"% Student Enrollment - Native Hawaiian or Other Pacific Islander": "enroll_hawaii_pacific_percent",
"% Student Enrollment - American Indian or Alaska Native": "enroll_indian_alaska_percent",
"% Student Enrollment - Two or More Races": "enroll_two_or_more_percent",
"% Student Enrollment - Children with Disabilities": "enroll_disabilities_percent",
"% Student Enrollment - IEP": "enroll_iep_percent",
"% Student Enrollment - EL": "enroll_el_percent",
"% Student Enrollment - Low Income": "enroll_low_income_percent",
"Student Enrollment - Total": "tot_enroll",
"Student Enrollment - White %": "enroll_white_percent",
"Student Enrollment - Black or African American %": "enroll_black_percent",
"Student Enrollment - Hispanic or Latino %": "enroll_hispanic_percent",
"Student Enrollment - Asian %": "enroll_asian_percent",
"Student Enrollment - Native Hawaiian or Other Pacific Islander %": "enroll_hawaii_pacific_percent",
"Student Enrollment - American Indian or Alaska Native %": "enroll_indian_alaska_percent",
"Student Enrollment - Two or More Races %": "enroll_two_or_more_percent",
"Student Enrollment - IEP %": "enroll_iep_percent",
"Student Enrollment - EL %": "enroll_el_percent",
"Student Enrollment - Low Income %": "enroll_low_income_percent"
}

# Define variables for district
DIS_VARS = {
"RCDTS": "id",
"$ Total Expenditures": "total_expenses",
"$ Local Property Taxes": "local_taxes_dollars",
"% Local Property Taxes": "local_taxes_percent",
"$ Other Local Funding": "other_funding_dollars",
"% Other Local Funding": "other_funding_percent",
"$ General State Aid": "state_aid_dollars",
"% General State Aid": "state_aid_percent",
"$ Other State Funding": "other_state_funding_dollars",
"% Other State Funding": "other_state_funding_percent",
"$ Federal Funding": "federal_funding_dollars",
"% Federal Funding": "federal_funding_percent",
"$ Total Revenue Source": "total_revenue_dollars",
"$ EAV per Pupil": "eav_per_pupil",
"$ Total School Tax Rate per $100": "tax_rate_per_100",
"$ Instructional Expenditure per Pupil": "instruction_expense_per_pupil",
"$ Operating Expenditures": "operating_expenses",
"$ Instruction": "instruction_dollars",
"% Instruction": "instruction_percent",
"$ General Admin": "admin_dollars",
"% General Admin": "admin_percent",
"$ Supporting Services": "supporting_services_dollars",
"% Supporting Services": "supporting_services_percent",
"$ Other Expenditures": "other_expenses_dollars",
"% Other Expenditures": "other_expenses_percent",
"$ Education Fund": "education_fund_dollars",
"% Education Fund": "education_fund_percent",
"$ Operations/B/M": "operations_b_m_dollars",
"% Operations/B/M": "operations_b_m_percent",
"$ Transportation": "transportation_dollars",
"% Transportation": "transportation_percent",
"$ Debt Service": "debt_service_dollars",
"% Debt Service": "debt_service_percent",
"$ Tort": "tort_dollars",
"% Tort": "tort_percent",
"$ Munic. Ret. / Soc. Security": "retirement_security_dollars",
"% Munic. Ret. / Soc. Security": "retirement_security_percent",
"$ Fire Prev. & Safety": "fire_safety_dollars",
"% Fire Prev. & Safety": "fire_safety_percent",
"$ Capital Projects Fund": "capital_projects_fund_dollars",
"% Capital Projects Fund": "capital_projects_fund_percent",
"Total Expenditures 2016-17": "total_expenses",
"Local Property Taxes 2016-17 - Dollars": "local_taxes_dollars",
"Local Property Taxes 2016-17 - Percent": "local_taxes_percent",
"Other Local Funding 2016-17  - Dollars": "other_funding_dollars",
"Other Local Funding 2016-17 - Percent": "other_funding_percent",
"General State Aid 2016-17 - Dollars": "state_aid_dollars",
"General State Aid 2016-17 - Percent": "state_aid_percent",
"Other State Funding 2016-17  - Dollars": "other_state_funding_dollars",
"Other State Funding 2016-17  - Percent": "other_state_funding_percent",
"Federal Funding 2016-17 - Dollars": "federal_funding_dollars",
"Federal Funding 2016-17 - Percent": "federal_funding_percent",
"Total Revenue Source 2016-17": "total_revenue_dollars",
"EAV per Pupil 2016-17": "eav_per_pupil",
"Total School Tax Rate per $100 2016-17": "tax_rate_per_100",
"Instructional Expenditure per Pupil 2016-17": "instruction_expense_per_pupil",
"Operating Expenditures 2016-17": "operating_expenses",
"Instruction 2016-17 - Dollars": "instruction_dollars",
"Instruction 2016-17 - Dollars %": "instruction_percent",
"General Admin 2016-17 - Dollars": "admin_dollars",
"General Admin 2016-17 - Dollars %": "admin_percent",
"Supporting Services 2016-17 - Dollars": "supporting_services_dollars",
"Supporting Services 2016-17 - Dollars %": "supporting_services_percent",
"Other Expenditures 2016-17 - Dollars": "other_expenses_dollars",
"Other Expenditures 2016-17 - Dollars %": "other_expenses_percent",
"Education Fund 2016-17 - Dollars": "education_fund_dollars",
"Education Fund 2016-17 - Dollars %": "education_fund_percent",
"Operations/B/M 2016-17 -Dollars": "operations_b_m_dollars",
"Operations/B/M 2016-17 -Dollars %": "operations_b_m_percent",
"Transportation 2016-17 - Dollars": "transportation_dollars",
"Transportation 2016-17 - Dollars %": "transportation_percent",
"Debt Service 2016-17 - Dollars": "debt_service_dollars",
"Debt Service 2016-17 - Dollars %": "debt_service_percent",
"Tort 2016-17 - Dollars": "tort_dollars",
"Tort 2016-17 - Dollars %": "tort_percent",
"Munic. Ret. / Soc. Security 2016-17 - Dollars": "retirement_security_dollars",
"Munic. Ret. / Soc. Security 2016-17 - Dollars %": "retirement_security_percent",
"Fire Prev. & Safety 2016-17 - Dollars": "fire_safety_dollars",
"Fire Prev. & Safety 2016-17 - Dollars %": "fire_safety_percent",
"Capital Projects Fund 2016-17 - Dollars": "capital_projects_fund_dollars",
"Capital Projects Fund 2016-17 - Dollars %": "capital_projects_fund_percent",
"$ Total Expenditures": "total_expenses",
"$ Local Property Taxes 2017-18": "local_taxes_dollars",
"% Local Property Taxes 2017-18": "local_taxes_percent",
"$ Other Local Funding 2017-18": "other_funding_dollars",
"% Other Local Funding 2017-18": "other_funding_percent",
"$ General State Aid 2017-18": "state_aid_dollars",
"% General State Aid 2017-18": "state_aid_percent",
"$ Other State Funding 2017-18": "other_state_funding_dollars",
"% Other State Funding 2017-18": "other_state_funding_percent",
"$ Federal Funding 2017-18": "federal_funding_dollars",
"% Federal Funding 2017-18": "federal_funding_percent",
"$ Total Revenue Source 2017-18": "total_revenue_dollars",
"$ EAV per Pupil 2017-18": "eav_per_pupil",
"$ Total School Tax Rate per $100 2017-18": "tax_rate_per_100",
"$ Instructional Expenditure per Pupil 2017-18": "instruction_expense_per_pupil",
"$ Operating Expenditures 2017-18": "operating_expenses",
"$ Instruction 2017-18": "instruction_dollars",
"% Instruction 2017-18": "instruction_percent",
"$ General Admin 2017-18": "admin_dollars",
"% General Admin 2017-18": "admin_percent",
"$ Supporting Services 2017-18": "supporting_services_dollars",
"% Supporting Services 2017-18": "supporting_services_percent",
"$ Other Expenditures 2017-18": "other_expenses_dollars",
"% Other Expenditures 2017-18": "other_expenses_percent",
"$ Education Fund 2017-18": "education_fund_dollars",
"% Education Fund 2017-18": "education_fund_percent",
"$ Operations/B/M 2017-18": "operations_b_m_dollars",
"% Operations/B/M 2017-18": "operations_b_m_percent",
"$ Transportation 2017-18": "transportation_dollars",
"% Transportation 2017-18": "transportation_percent",
"$ Debt Service 2017-18": "debt_service_dollars",
"% Debt Service 2017-18": "debt_service_percent",
"$ Tort 2017-18": "tort_dollars",
"% Tort 2017-18": "tort_percent",
"$ Munic. Ret. / Soc. Security 2017-18": "retirement_security_dollars",
"% Munic. Ret. / Soc. Security 2017-18": "retirement_security_percent",
"$ Fire Prev. & Safety 2017-18": "fire_safety_dollars",
"% Fire Prev. & Safety 2017-18": "fire_safety_percent",
"$ Capital Projects Fund 2017-18": "capital_projects_fund_dollars",
"% Capital Projects Fund 2017-18": "capital_projects_fund_percent"
}

# Define a function to load and preprocess the data for a single year
def load_and_preprocess_data(year):
    
    # Update the file path for each year
    file_path = f"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/RawData/ISBEReportCard/ISBE_IRC_{year}.xlsx"
    # Load data for the year
    isbe_gen = pd.read_excel(file_path, sheet_name="General")
    if (year == 18 or year == 19):
        isbe_fin = pd.read_excel(file_path, sheet_name="Financial")
    else:
        isbe_fin = pd.read_excel(file_path, sheet_name="Finance")
    
    # Rename variables in isbe_gen based on sch_vars
    isbe_gen.rename(columns=SCH_VARS, inplace=True)

    # Getting list of unique columns
    sch_vars_list = []
    for var_name in SCH_VARS.values():
        if var_name in sch_vars_list:
            continue
        sch_vars_list.append(var_name)


    # Ensure the column "enroll_disabilities_percent" exists in the DataFrame (in 2018 it does not exist)
    if "enroll_disabilities_percent" not in isbe_gen.columns:
        # Add the column with NaN values in the desired position
        disabilities_index = sch_vars_list.index("enroll_disabilities_percent")
        isbe_gen.insert(disabilities_index, "enroll_disabilities_percent", np.nan)

    # Drop columns that are not in sch_vars
    isbe_sch = isbe_gen[sch_vars_list]

    # Rename variables in isbe_fin based on dis_vars
    isbe_fin.rename(columns=DIS_VARS, inplace=True)

    # Drop columns that are not in dis_vars, temporary second half of district data
    isbe_dis_temp = isbe_fin[list(set(DIS_VARS.values()))]

    # Create the district dataset using the school one and eliminating School Name and School Type
    isbe_dis = isbe_sch.drop(columns=["sch_name", "sch_type"])
    isbe_dis = isbe_dis.loc[isbe_dis["type"] == "District", :] # only keeping district rows

    # Limitting school dataset to only schools
    isbe_sch = isbe_sch[isbe_sch["type"] == "School"]

    # Getting final district dataset
    isbe_dis = pd.merge(isbe_dis, isbe_dis_temp, on="id", how="left")

    # Add a "Year" column to track the year
    isbe_sch['year'] = year
    isbe_dis['year'] = year

    return isbe_sch, isbe_dis

def main():
    """
    """
    for year in range(18, 23):
        isbe_sch, isbe_dis = load_and_preprocess_data(year)

        # Save the school and district datasets to separate CSV files
        isbe_sch.to_csv(f"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/CleanData/Inputs/ISBE/sch_short_{year}.csv", index=False)
        isbe_dis.to_csv(f"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/CleanData/Inputs/ISBE/dis_short_{year}.csv", index=False)


if __name__ == "__main__":
    main()

# Note to self: Add docstrings and relative paths, put the dictionaries in a separate file (json)