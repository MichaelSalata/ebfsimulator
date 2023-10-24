'''
@ Author: Manuel Mendez
'''

import pandas as pd
import numpy as np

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

    # Define variables for school
    sch_vars = [
    "RCDTS",
    "Type",
    "School Name",
    "District",
    "City",
    "County",
    "District Type",
    "District Size",
    "School Type",
    "# Student Enrollment",
    "% Student Enrollment - White",
    "% Student Enrollment - Black or African American",
    "% Student Enrollment - Hispanic or Latino",
    "% Student Enrollment - Asian",
    "% Student Enrollment - Native Hawaiian or Other Pacific Islander",
    "% Student Enrollment - American Indian or Alaska Native",
    "% Student Enrollment - Two or More Races",
    "% Student Enrollment - Children with Disabilities",
    "% Student Enrollment - IEP",
    "% Student Enrollment - EL",
    "% Student Enrollment - Low Income",
    ]

    # Define variables for district
    dis_vars = [
    "RCDTS",
    "$ Total Expenditures",
    "$ Local Property Taxes",
    "% Local Property Taxes",
    "$ Other Local Funding",
    "% Other Local Funding",
    "$ General State Aid",
    "% General State Aid",
    "$ Other State Funding",
    "% Other State Funding",
    "$ Federal Funding",
    "% Federal Funding",
    "$ Total Revenue Source",
    "$ EAV per Pupil",
    "$ Total School Tax Rate per $100",
    "$ Instructional Expenditure per Pupil",
    "$ Operating Expenditures",
    "$ Instruction",
    "% Instruction",
    "$ General Admin",
    "% General Admin",
    "$ Supporting Services",
    "% Supporting Services",
    "$ Other Expenditures",
    "% Other Expenditures",
    "$ Education Fund",
    "% Education Fund",
    "$ Operations/B/M",
    "% Operations/B/M",
    "$ Transportation",
    "% Transportation",
    "$ Debt Service",
    "% Debt Service",
    "$ Tort",
    "% Tort",
    "$ Munic. Ret. / Soc. Security",
    "% Munic. Ret. / Soc. Security",
    "$ Fire Prev. & Safety",
    "% Fire Prev. & Safety",
    "$ Capital Projects Fund",
    "% Capital Projects Fund"
]

    # Define variable name modifications for the year 2018
    if year == 18:
        sch_vars.remove("% Student Enrollment - Children with Disabilities") # not in 2018
            
        gen_modifications = {
            "# Student Enrollment": "Student Enrollment - Total",
            "% Student Enrollment - White": "Student Enrollment - White %",
            "% Student Enrollment - Black or African American": "Student Enrollment - Black or African American %",
            "% Student Enrollment - Hispanic or Latino": "Student Enrollment - Hispanic or Latino %",
            "% Student Enrollment - Asian": "Student Enrollment - Asian %",
            "% Student Enrollment - Native Hawaiian or Other Pacific Islander": "Student Enrollment - Native Hawaiian or Other Pacific Islander %",
            "% Student Enrollment - American Indian or Alaska Native": "Student Enrollment - American Indian or Alaska Native %",
            "% Student Enrollment - Two or More Races": "Student Enrollment - Two or More Races %",
            "% Student Enrollment - IEP": "Student Enrollment - IEP %",
            "% Student Enrollment - EL": "Student Enrollment - EL %",
            "% Student Enrollment - Low Income": "Student Enrollment - Low Income %",
        }

        fin_modifications = {
            "$ Total Expenditures": "Total Expenditures 2016-17",
            "$ Local Property Taxes": "Local Property Taxes 2016-17 - Dollars",
            "% Local Property Taxes": "Local Property Taxes 2016-17 - Percent",
            "$ Other Local Funding": "Other Local Funding 2016-17  - Dollars",
            "% Other Local Funding": "Other Local Funding 2016-17 - Percent",
            "$ General State Aid": "General State Aid 2016-17 - Dollars",
            "% General State Aid": "General State Aid 2016-17 - Percent",
            "$ Other State Funding": "Other State Funding 2016-17  - Dollars",
            "% Other State Funding": "Other State Funding 2016-17  - Percent",
            "$ Federal Funding": "Federal Funding 2016-17 - Dollars",
            "% Federal Funding": "Federal Funding 2016-17 - Percent",
            "$ Total Revenue Source": "Total Revenue Source 2016-17",
            "$ EAV per Pupil": "EAV per Pupil 2016-17",
            "$ Total School Tax Rate per $100": "Total School Tax Rate per $100 2016-17",
            "$ Instructional Expenditure per Pupil": "Instructional Expenditure per Pupil 2016-17",
            "$ Operating Expenditures": "Operating Expenditures 2016-17",
            "$ Instruction": "Instruction 2016-17 - Dollars",
            "% Instruction": "Instruction 2016-17 - Dollars %",
            "$ General Admin": "General Admin 2016-17 - Dollars",
            "% General Admin": "General Admin 2016-17 - Dollars",
            "$ Supporting Services": "Supporting Services 2016-17 - Dollars",
            "% Supporting Services": "Supporting Services 2016-17 - Dollars %",
            "$ Other Expenditures": "Other Expenditures 2016-17 - Dollars",
            "% Other Expenditures": "Other Expenditures 2016-17 - Dollars %",
            "$ Education Fund": "Education Fund 2016-17 - Dollars",
            "% Education Fund": "Education Fund 2016-17 - Dollars %",
            "$ Operations/B/M": "Operations/B/M 2016-17 -Dollars",
            "% Operations/B/M": "Operations/B/M 2016-17 -Dollars %",
            "$ Transportation": "Transportation 2016-17 - Dollars",
            "% Transportation": "Transportation 2016-17 - Dollars %",
            "$ Debt Service": "Debt Service 2016-17 - Dollars",
            "% Debt Service": "Debt Service 2016-17 - Dollars %",
            "$ Tort": "Tort 2016-17 - Dollars",
            "% Tort": "Tort 2016-17 - Dollars %",
            "$ Munic. Ret. / Soc. Security": "Munic. Ret. / Soc. Security 2016-17 - Dollars",
            "% Munic. Ret. / Soc. Security": "Munic. Ret. / Soc. Security 2016-17 - Dollars %",
            "$ Fire Prev. & Safety": "Fire Prev. & Safety 2016-17 - Dollars",
            "% Fire Prev. & Safety": "Fire Prev. & Safety 2016-17 - Dollars %",
            "$ Capital Projects Fund": "Capital Projects Fund 2016-17 - Dollars",
            "% Capital Projects Fund": "Capital Projects Fund 2016-17 - Dollars %"
        }
    
        # Update the variable names for 2018
        sch_vars = [gen_modifications.get(var, var) for var in sch_vars]
        dis_vars = [fin_modifications.get(var, var) for var in dis_vars]
    
    elif year == 19:
        
        fin_modifications = {
            "$ Total Expenditures": "$ Total Expenditures 2017-18",
            "$ Local Property Taxes": "% Local Property Taxes 2017-18",
            "% Local Property Taxes": "$ Other Local Funding 2017-18",
            "$ Other Local Funding": "% Other Local Funding 2017-18",
            "% Other Local Funding": "$ General State Aid 2017-18",
            "$ General State Aid": "% General State Aid 2017-18",
            "% General State Aid": "$ Other State Funding 2017-18",
            "$ Other State Funding": "% Other State Funding 2017-18",
            "% Other State Funding": "$ Federal Funding 2017-18",
            "$ Federal Funding": "% Federal Funding 2017-18",
            "% Federal Funding": "$ Total Revenue Source 2017-18",
            "$ Total Revenue Source": "$ EAV per Pupil 2017-18",
            "$ EAV per Pupil": "$ Total School Tax Rate per $100 2017-18",
            "$ Total School Tax Rate per $100": "$ Instructional Expenditure per Pupil 2017-18",
            "$ Instructional Expenditure per Pupil": "$ Operating Expenditures 2017-18",
            "$ Operating Expenditures": "$ Instruction 2017-18",
            "$ Instruction": "% Instruction 2017-18",
            "% Instruction": "$ General Admin 2017-18",
            "$ General Admin": "% General Admin 2017-18",
            "% General Admin": "$ Supporting Services 2017-18",
            "$ Supporting Services": "% Supporting Services 2017-18",
            "% Supporting Services": "$ Other Expenditures 2017-18",
            "$ Other Expenditures": "% Other Expenditures 2017-18",
            "% Other Expenditures": "$ Education Fund 2017-18",
            "$ Education Fund": "% Education Fund 2017-18",
            "% Education Fund": "$ Operations/B/M 2017-18",
            "$ Operations/B/M": "% Operations/B/M 2017-18",
            "% Operations/B/M": "$ Transportation 2017-18",
            "$ Transportation": "% Transportation 2017-18",
            "% Transportation": "$ Debt Service 2017-18",
            "$ Debt Service": "% Debt Service 2017-18",
            "% Debt Service": "$ Tort 2017-18",
            "$ Tort": "% Tort 2017-18",
            "% Tort": "$ Munic. Ret. / Soc. Security 2017-18",
            "$ Munic. Ret. / Soc. Security": "% Munic. Ret. / Soc. Security 2017-18",
            "% Munic. Ret. / Soc. Security": "$ Fire Prev. & Safety 2017-18",
            "$ Fire Prev. & Safety": "$ Fire Prev. & Safety 2017-18",
            "% Fire Prev. & Safety": "% Fire Prev. & Safety 2017-18",
            "$ Capital Projects Fund": "$ Capital Projects Fund 2017-18",
            "% Capital Projects Fund": "% Capital Projects Fund 2017-18"
        }

        # Update the variable names for 2019
        dis_vars = [fin_modifications.get(var, var) for var in dis_vars]

    # Subset of school variables
    isbe_sch = isbe_gen[sch_vars]

    # Create the district dataset, eliminating School Name and School Type
    isbe_dis = isbe_sch.drop(columns=["School Name", "School Type"])
    isbe_dis = isbe_dis.loc[isbe_dis["Type"] == "District", :]

    # Limitting school dataset
    isbe_sch = isbe_dis.loc[isbe_dis["Type"] == "School", :]
        
    # Building temporary second half of district data
    isbe_dis_temp = isbe_fin[dis_vars]

    # Getting final district dataset
    isbe_dis = pd.merge(isbe_dis, isbe_dis_temp, on="RCDTS", how="left")

    # Add a "Year" column to track the year
    isbe_sch['Year'] = year
    isbe_dis['Year'] = year

    return isbe_sch, isbe_dis

# Iterate over the years
for year in range(18, 23):
    isbe_sch, isbe_dis = load_and_preprocess_data(year)

    # Save the school and district datasets to separate CSV files
    isbe_sch.to_csv(f"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/CleanData/Inputs/ISBE/sch_short_{year}.csv", index=False)
    isbe_dis.to_csv(f"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/CleanData/Inputs/ISBE/dis_short_{year}.csv", index=False)
