# -*- coding: utf-8 -*-
"""
Created on Thu Sep 21 10:54:12 2023

@author: Micaelan Valesky
"""
import pandas as pd
#TODO: export all sets/dicts to csvs

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
# Will need to change path for each year, for now. Might automate later, if
#   necessary
file_path = r"C:/Users/Micaelan Valesky/Documents/ebfStuff/repos/ebfsimulator/Data/RawData/EBFCalcWorkbooks/FY-24-Evidence-Based-Funding-Full-Calc.xlsx"
save_path = r"C:/Users/Micaelan Valesky/Documents/ebfStuff/repos/ebfsimulator/Data/CleanData/Inputs/DistrictLevel/ILFY24"

#TODO: get rid of total columns in PSI and LCT rips, rerun this again
##################### IMPORTANT NOTE ########################################
# You will receive a prompt in the console to input the year of the data
# you're extracting. Please type the year in four-digit, 20XX format,
# then press enter.

year = input('What is the fiscal year associated with the data you are extracting?\nEnter as 20XX format.\n')
year = int(year)

#year = 2022

# FUNCTIONS ##################################################################
# def cleanSet(df, newnames, colDropIdx):
#     df = df.drop(df.columns[colDropIdx:], axis=1)
#     df.columns = newnames
#     return df

# CLEANING ###################################################################
#name : (sheet_name, skiprows, nrows), column names
# WILL NEED TO KEEP AN EYE ON SKIPROWS AND NROWS ACROSS YEARS, LOOK FOR
#   CHANGES
excel_data_loc = {
    "protoschool" : (('Control Variables', 2, 3),["prototypical_school", "ideal_size"]),
    "avgsalary"   : (('Control Variables', 7, 4),["grade", "core_teacher", "guidance_counselor", "social_worker",
                            "school_psychologist", "librarian_mediaspecialist", "school_nurse",
                            "principal", "assistant_principal"]),
    "assumedsalary" : (('Control Variables', 13, 4),["grade", "school_site_staff", "noninstruction_assistant"] ),
    "CIclasssize" : (('Control Variables', 20, 3),["grade", "li", "nonli"]),
    "CIinvestments" : (('Control Variables', 26, 4),["grade", "specialists_per_of_coreteachers", "instructional_facilitators",
                                  "core_intervention_teacher", "guidance_counselor", "nurse", "supervisory_aide",
                                  "librarian", "librarian_aide", "principal", "assistant_principal", "school_site_staff"]),
    "CIsubsalary" : (('Control Variables', 32, 4),["subtype", "daily_salary"]),
    "PSIperstudent" : (('Control Variables', 41, 4),["grade", "gifted", "professional_development", "instructional_material",
                                       "assessments", "tech", "student_activities"]),
    "PSIcentralserv" : (('Control Variables', 47, 3),["grade", "maint_ops", "central_office", "employee_benefits",
                                           "employee_benefits_central", "employee_benefits_maint_ops"]),
    "AIlowincome" : (('Control Variables', 56, 4),["grade", "intervention_teacher", "pupil_support",
                                         "extended_day_teacher", "summerschool_teacher"]),
    "AIenglearn" : (('Control Variables', 63, 4),["grade", "intervention_teacher", "pupil_support",
                                         "extended_day_teacher", "summerschool_teacher",
                                         "english_learner_core_teacher"]),
    "AIsped" : (('Control Variables', 70, 4),["grade", "sped_core_teacher", "instructional_assistant", "pyschologist"])}

cv_dict = {}

for name, params in excel_data_loc.items():
    (sheet_name, skiprows, nrows), col_names = params
    num_cols = len(col_names)
    tmpdf = pd.read_excel(file_path,
                            sheet_name=sheet_name,
                            skiprows=skiprows,
                            nrows=nrows)
    tmpdf = tmpdf.drop(tmpdf.columns[num_cols:], axis=1)
    tmpdf.columns = col_names
    
    cv_dict[name] = tmpdf


tier_data_loc = {
    'targetRatios' : (('Base Calc', 'AA:AD', 4, 1), ['Tier1', 'Tier2', 'Tier3', 'Tier4']),
    'maxTierFundPerStud' : (('Base Calc', 'AG:AK', 3, 1), ['Tier1', 'Tier2', 'Tier2FIN', 'Tier3', 'Tier4']),
    'fundAllocRate' : (('Base Calc', 'AM:AP', 4, 1), ['Tier1', 'Tier2', 'Tier3', 'Tier4'])
    }    

tier_dict = {}

for name, params in tier_data_loc.items():
    (sheet_name, usecols, skiprows, nrows), col_names = params
    num_cols = len(col_names)
    tmpdf = pd.read_excel(file_path,
                          sheet_name=sheet_name,
                          skiprows=skiprows,
                          nrows=nrows,
                          usecols=usecols)
    tmpdf.columns=col_names
    tier_dict[name] = tmpdf
    

# this
# f(il_fy23_cvs_assumedsalary_raw)
# is the same as
# f(df_dict["assumedsalary"])
# if we need to use old names
# il_fy23_cvs_assumedsalary_raw = df_dict["assumedsalary"]
# how to access things in dictframe
#   df_dict["protoschool"].loc[:,"ideal_size"]

# list of dataframes (for easy export later)
dictOfDfs = {}

## LOCAL CAPACITY TARGET columns that are not calculated ####################
lct_raw = pd.read_excel(file_path, sheet_name='Local Capacity Target', skiprows=4)
if year == 2024:
    lct_clean = lct_raw[['District ID', '2022 CPPRT', 'FY 17 SGSA']]
    lct_clean = lct_clean.rename(columns={'District ID':'distid', '2022 CPPRT':'CPPRT', 'FY 17 SGSA':'FY17SGSA'})
else:
    lct_clean = lct_raw[['District ID', 'CPPRT', 'FY 17 SGSA']]
    lct_clean = lct_clean.rename(columns={'District ID':'distid', 'FY 17 SGSA':'FY17SGSA'})
#drop total rows
lct_clean = lct_clean[pd.isna(lct_clean['distid']) == False]
dictOfDfs['LCT_clean'] = lct_clean

## PER STUDENT INVESTMENT column that is not calculated #####################
if year != 2018:
    prevyear1 = year-1
    prevyear1 = str(prevyear1)
    stryeartrunc = prevyear1[-2:]
    psi_raw = pd.read_excel(file_path, sheet_name='Per Student Investments', skiprows=5)
    if (year == 2023) | (year == 2022) | (year==2024):
        techFundBonus = psi_raw[['District ID', f'1 = FY {stryeartrunc} % of Adequacy < 90%']]
        techFundBonus = techFundBonus.rename(columns={'District ID':'distid'})
    else:
        techFundBonus = psi_raw[['District ID', f'1 = Tier 1 or 2 in FY {stryeartrunc}']]
        techFundBonus = techFundBonus.rename(columns={'District ID':'distid'})
    #drop total rows
    techFundBonus = techFundBonus[pd.isna(techFundBonus['distid']) == False]
    dictOfDfs['PSI_techFundBonus'] = techFundBonus

## ENROLL-ALL ###############################################################

# Read data from the "ENROLL-ALL" sheet, skipping the first 4 rows
enroll_all_raw = pd.read_excel(file_path, sheet_name='ENROLL-ALL', skiprows=4, usecols="A:AK")

# drop "TOTAL" row
enroll_all_raw = enroll_all_raw.drop([len(enroll_all_raw)-1])

# fy22 has extra blank, but named, columns
# if 'fy2022' in file_path:
#     enroll_all_raw = enroll_all_raw.iloc[:,0:-3]

# New column names
new_names = [
    "distid", "distname", "county", "orgtype", "greaterof", "tot_ase", "delete1", "enroll_k_3", "enroll_4_12",
    "delete2", "enroll_4_8", "enroll_9_12", "delete3", "enroll_dist_elem", "enroll_dist_hs", "enroll_dist_reg",
    "delete4", "enroll_school_elem_pk_5", "enroll_school_elem_k_5", "enroll_school_mid_6_8", "enroll_school_hs_9_12",
    "delete5", "enroll_sped_pk", "enroll_k_all", "enroll_1", "enroll_2", "enroll_3", "enroll_4", "enroll_5",
    "enroll_6", "enroll_7", "enroll_8", "enroll_9", "enroll_10", "enroll_11", "enroll_12", "total"
]

# Rename columns
enroll_all_raw.columns = new_names

# Drop 'delete' columns
enroll_all_clean = enroll_all_raw.drop(['delete1','delete2',
                                        'delete3','delete4',
                                        'delete5'], axis=1)

# Remove raw dataframe
del enroll_all_raw

dictOfDfs["enroll_all_clean"] = enroll_all_clean

## ENROLL- LOW INCOME ###############################################

# Read data from the "ENROLL- LOW INCOME" sheet, skipping the first 5 rows
enroll_li_raw = pd.read_excel(file_path, sheet_name='ENROLL- LOW INCOME', skiprows=5)

# drop "TOTAL" row
enroll_li_raw = enroll_li_raw.drop([len(enroll_li_raw)-1])

dhsYears = [year-4, year-3, year-2]
# New column names
new_names = [
    "distid", "distname", f"dhs_{dhsYears[0]}", f"dhs_{dhsYears[1]}", f"dhs_{dhsYears[2]}", "dhs_3yravg", "dhs_final", "delete8", "tot_ase", "li_per",
    "enroll_k_3", "enroll_k_3_li", "enroll_k_3_noli", "delete14", "enroll_4_8", "enroll_4_8_li", "enroll_4_8_noli",
    "delete18", "enroll_9_12", "enroll_9_12_li", "enroll_9_12_noli"
]

# Rename columns
enroll_li_raw.columns = new_names

# drop empty columns
enroll_li_clean = enroll_li_raw.drop(['delete14','delete18',
                                      'delete8'], axis=1)

# delete raw frame
del enroll_li_raw

dictOfDfs["enroll_li_clean"] = enroll_li_clean


## ENROLL - LI - ROE ##########################################################

if year >= 2020: # 2019 and 2018 don't have this tab
    # Read data from the "ENROLL - LI - ROE" sheet, skipping the first 4 rows
    enroll_li_roe_clean = pd.read_excel(file_path, sheet_name="ENROLL - LI - ROE", skiprows=4)

    # New column names
    new_names = [
    "distid", "regionalprogname", "regionalnum", "region_ase_sum", "region_li_sum", "region_li_per"
    ]

    # Rename columns
    enroll_li_roe_clean.columns = new_names

    dictOfDfs["enroll_li_roe_clean"] = enroll_li_roe_clean


# ROE-LI Data ################################################################

if year > 2019: # only years after 2019 have this sheet
    # Read data from the "ROE-LI Data" sheet, skipping the first 5 rows
    roe_li_data_clean = pd.read_excel(file_path, sheet_name=' ROE-LI Data', skiprows=5)

    # New column names
    new_names = ["roenum", "distid", "distname", "tot_ase", "li_per", "tot_li"]

    # Rename columns
    roe_li_data_clean.columns = new_names

    dictOfDfs["roe_li_data_clean"] = roe_li_data_clean


## ENROLL - EL ###############################################################

# Read data from the "ENROLL - EL" sheet, skipping the first 5 rows
enroll_el_raw = pd.read_excel(file_path, sheet_name="ENROLL - EL", skiprows=5)

#drop total row
enroll_el_clean = enroll_el_raw.drop(len(enroll_el_raw)-1)

years = [year-3, year-2, year-1]
# New column names
new_names = [
    "distid", "distname", f"el_{years[0]}", f"el_{years[1]}", f"el_{years[2]}", "delete6", "el_3yravg", "delete8", "el_final", "selected"
]

# Rename columns
enroll_el_clean.columns = new_names

# drop 'delete' columns
enroll_el_clean = enroll_el_clean.drop(['delete6', 'delete8'],
                                                   axis = 1)

del enroll_el_raw

dictOfDfs["enroll_el_clean"] = enroll_el_clean

## REGION FACTOR ############################################################

# Read data from the "REGION FACTOR" sheet, skipping the first 5 rows
region_factor_clean = pd.read_excel(file_path, sheet_name="REGION FACTOR", skiprows=5)


# New column names
new_names = [
    "distid", "distname", "county", "tot_ase", "countyfips", "cwi_2013", "adj_counties_num", "weight_ident",
    "orig_county_weight", "adj_county_weight", "adj_county_tot_index", "delete12", "adj_county_index_avg",
    "delete14", "adjusted_index_value", "delete16", "cwi_final", "delete18", "cwi_stateweight", "delete20",
    "region_factor_ebm"
]

# Rename columns
region_factor_clean.columns = new_names

# drop 'delete' columns
region_factor_clean = region_factor_clean.drop(['delete12',
                                                'delete14',
                                                'delete16',
                                                'delete18',
                                                'delete20'],
                                               axis = 1)
# drop total row
region_factor_clean = region_factor_clean.drop([len(region_factor_clean)-1])

dictOfDfs["region_factor_clean"] = region_factor_clean


## ADJUSTED OTR ##############################################################

# Read data from the "ADJUSTED OTR" sheet, skipping the first 5 rows
adjusted_otr_clean = pd.read_excel(file_path, sheet_name="ADJUSTED OTR ", skiprows=5)

years = [year-3, year-2, year-1]
# New column names
new_names = [
    "distid", "distname", f"ty_{years[0]}_otr", f"real_eav_{years[0]}", "delete5", f"exp_transpo_fy{years[1]}", "delete7",
    f"rev_transpo_fy{years[1]}", "delete9", "tranporate", "revsurplus", f"ty_{years[0]}_adjusted_otr", "delete13",
    f"otr_finaladjusted_{years[0]}", "otr_final"
]

# Rename columns
adjusted_otr_clean.columns = new_names

# drop 'delete' columns
adjusted_otr_clean = adjusted_otr_clean.drop(['delete5',
                                             'delete7',
                                             'delete9',
                                             'delete13'],
                                            axis = 1)

# drop total row
adjusted_otr_clean = adjusted_otr_clean.drop([len(adjusted_otr_clean)-1])

dictOfDfs["adjusted_otr_clean"] = adjusted_otr_clean


## ADJUSTED_EAV ##############################################################

# Read data from the "ADJUSTED_EAV" sheet, skipping the first 5 rows
adjusted_eav_clean = pd.read_excel(file_path, sheet_name="ADJUSTED_EAV", skiprows=5)

years = [year-5, year-4, year-3, year-2, year-1]

#TODO: CHECK THIS SECTION IN YEARS BEFORE 2022 TO SEE WHAT COL NAMES ARE
if year == 2024:
    new_names = [
    "distid", "distname", "delete3", f"adjeav_fy{years[4]}", "previousyear_eav", "delete6", f"realeav_{years[0]}",
    f"realeav_{years[1]}", f"realeav_{years[2]}", "delete10", "average_adj_eav_condtest1", "delete12", "change_2021v2020",
    "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjusted_forebf",
    "final_eav"
    ]

elif year == 2023:
    new_names = [
    "distid", "distname", "delete3", f"adjeav_fy{years[4]}", "previousyear_eav", "delete6", f"realeav_{years[0]}",
    f"realeav_{years[1]}", f"realeav_{years[2]}", "delete10", "average_adj_eav_condtest1", "delete12", "change_2020v2019",
    "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjusted_forebf",
    "final_eav"
    ]
    
elif year == 2022:
    # New column names
    new_names = [
    "distid", "distname", "delete3", f"adjeav_fy{years[4]}", "previousyear_eav", "delete6", f"realeav_{years[0]}",
    f"realeav_{years[1]}", f"realeav_{years[2]}", "delete10", "average_adj_eav_condtest1", "delete12", f"change_{years[2]}vAvg",
    "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjusted_forebf",
    "final_eav"
    ]
    
elif year == 2020:
    new_names = [
        "distid", "distname", "delete3", f"adjeav_fy{years[4]}", "previousyear_eav", "delete6", f"realeav_{years[0]}",
        f"realeav_{years[1]}", f"realeav_{years[2]}", "delete10", "average_adj_eav_condtest1", "delete12", f"change_{years[2]}vAvg",
        "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjusted_forebf",
        "final_eav"
    ]

elif year == 2019:
    new_names = [
        "distid", "distname", "delete3", f"adjeav_fy{years[4]}", "previousyear_eav", "delete6", f"realeav_{years[0]}",
        f"realeav_{years[1]}", f"realeav_{years[2]}", "delete10", "average_adj_eav_condtest1", "delete12", f"change_{years[1]}vAvg",
        "decrease_10per_or_greater", "step1_adjusted", "step2_ptell", "eav_selected", "step3_adjusted_forebf",
        "final_eav"
    ]

elif year == 2018:
    new_names = [
    "distid", "distname", f"realeav_{years[0]}", f"realeav_{years[1]}", f"realeav_{years[2]}", "delete6", 
    "average_adj_eav_condtest1", "delete8", f"change_{years[2]}vAvg", "decrease_10per_or_greater", "step1_adjusted", 
    "step2_ptell", "eav_selected", "step3_adjusted_forebf", "final_eav"
    ]

# Rename columns
adjusted_eav_clean.columns = new_names

# drop 'delete' columns
if year == 2018:
    adjusted_eav_clean = adjusted_eav_clean.drop(['delete6',
                                             'delete8'],
                                            axis = 1)
else:
    adjusted_eav_clean = adjusted_eav_clean.drop(['delete3',
                                             'delete6',
                                             'delete10',
                                             'delete12'],
                                            axis = 1)
# drop totals row
adjusted_eav_clean = adjusted_eav_clean.drop([len(adjusted_eav_clean)-1])

dictOfDfs["adjusted_eav_clean"] = adjusted_eav_clean

# REAL EAV CALC ###############################################################

# Read data from the "REAL EAV CALC" sheet, skipping the first 5 rows and reading only 853 rows
real_eav_clean = pd.read_excel(file_path, sheet_name='REAL EAV CALC', skiprows=5)

years = [year-3]
#2022 has two wonky blank columns that get read in for some reason
if year == 2022:
    real_eav_clean = real_eav_clean.drop(['Unnamed: 8',
                                         'Unnamed: 9'],
                                         axis = 1)
# New column names
new_names = [
    "distid", "distname", f"origeav_{years[0]}", f"abatements_{years[0]}", f"ez_abatements_{years[0]}", f"ptab_adj_{years[0]}", f"coe_{years[0]}", f"real_eav_{years[0]}"
]

# Rename columns
real_eav_clean.columns = new_names

# drop totals row
real_eav_clean = real_eav_clean.drop([len(real_eav_clean)-1])

dictOfDfs["real_eav_clean"] = real_eav_clean


# PTELL EAV CALC #############################################################

# Read data from the "PTELL EAV CALC" sheet, skipping the first 5 rows and reading only 851 rows
ptell_eav_clean = pd.read_excel(file_path, sheet_name='PTELL EAV CALC', skiprows=5)

#2022 and 2023 have one wonky blank column at the end that gets read in
ptell_eav_clean = ptell_eav_clean.iloc[:, 0:-1]

years = [year-4, year-3, year-2, year-1]
# New column names
new_names = [
    "distid", "distname", "nonptell", f"origeav_{years[1]}", f"limitingrate_{years[1]}", f"origeav_{years[0]}", f"orig_otr_{years[0]}", f"ptell_ratio_{years[1]}",
    f"eav_fy{years[3]}", f"appeal_board_abatements_{years[1]}", f"nuprop_{years[1]}", f"rectif_{years[1]}", f"annex_{years[1]}", f"detach_{years[1]}", f"real_eav_{years[1]}", f"ptell_eav_{years[1]}",
    "eav_type"
]

# Rename columns
ptell_eav_clean.columns = new_names

#drop totals row
ptell_eav_clean = ptell_eav_clean.drop([len(ptell_eav_clean)-1])

dictOfDfs["ptell_eav_clean"] = ptell_eav_clean


## FY XX BFM #################################################################

if year > 2018: # 2018 doesnt have this sheet

    # Read data from the "FY 21 BFM" sheet, skipping the first 5 rows
    yearstr = str(year-1)
    bfm_prevYear_clean = pd.read_excel(file_path, sheet_name=f"FY {yearstr[2:]} BFM", skiprows=5)

    # drop stupid spacer columns
    #   2022 has an extra one
    if year == 2022:
        bfm_prevYear_clean = bfm_prevYear_clean.drop(columns=['Unnamed: 6',
                                                            'Unnamed: 8',
                                                            'Unnamed: 10'],
                                                            axis = 1)

    elif year == 2020:
        bfm_prevYear_clean = bfm_prevYear_clean.drop(columns=['Unnamed: 7',
                                                            'Unnamed: 9'],
                                                            axis = 1)
        # 2020 doesnt have Org Type so we will add it
        df1 = bfm_prevYear_clean.iloc[:, :8]
        df2 = bfm_prevYear_clean.iloc[:, 9:]
        vlookup_df = pd.read_excel(file_path, sheet_name='Base Calc', skiprows=10)
        df1 = df1.merge(vlookup_df[['District ID', 'Organization Type']], on='District ID', how='left')
        bfm_prevYear_clean = pd.concat([df1, df2], axis=1)
        #remove total rows... for some reason, there are three now?
        bfm_prevYear_clean = bfm_prevYear_clean[pd.isna(bfm_prevYear_clean['District ID']) == False]

    elif year == 2019:
        bfm_prevYear_clean = bfm_prevYear_clean.drop(columns=['Unnamed: 5'],
                                                            axis = 1)
        # 2019 doesnt have Org Type so we will add it
        vlookup_df = pd.read_excel(file_path, sheet_name='Base Calc', skiprows=10)
        bfm_prevYear_clean = bfm_prevYear_clean.merge(vlookup_df[['District ID', 'Organization Type']], on='District ID', how='left')
    
    elif year == 2024:
        bfm_prevYear_clean = bfm_prevYear_clean.drop(columns=['Unnamed: 6'],
                                                        axis = 1)

    else:
        bfm_prevYear_clean = bfm_prevYear_clean.drop(columns=['Unnamed: 6',
                                                        'Unnamed: 8'],
                                                        axis = 1)

    years = year-1
    # New column names
    #TODO: CHECK THIS SECTION IN OLDER YEARS
    if year == 2024:
        new_names = [
            "distid", "distname", f"final_tierfunding_fy{years}", f"bfm_fy{years}_hh", f"fy{years}_prop_tax_relief",
            f"ebf_corrections_fy{years}", f"total_bfm_fy{years}"
        ]        
    
    elif year == 2023:
        new_names = [
            "distid", "distname", f"final_tierfunding_fy{years}", f"bfm_fy{years}_hh", f"fy{years}_prop_tax_relief",
            f"ebf_corrections_fy{years}", f"total_bfm_fy{years}", "orgtype"
        ]

    elif year == 2022:
        new_names = [
            "distid", "distname", f"final_tierfunding_fy{years}", f"bfm_fy{years}_hh", "dist_intervention_funds",
            f"ebf_corrections_fy{years}", f"total_bfm_fy{years}", "orgtype", f"fy{years}_tot_state_contribution_correction"
        ]
        
    elif year == 2020:
        new_names = [
            "distid", "distname", f"final_tierfunding_fy{years}", f"bfm_fy{years}_hh", f"fy{years}_prop_tax_relief",
            "fy_18_supplemental", "fy_19_supplemental", f"total_bfm_fy{years}", "orgtype"#, f"fy{years}_tot_state_contribution_correction"
        ]

    elif year == 2019:
        new_names = [
            "distid", "distname", f"final_tierfunding_fy{years}", f"bfm_fy{years}_hh", "supplemental_grant", f"total_bfm_fy{years}", "orgtype"
        ]

    # Rename columns
    bfm_prevYear_clean.columns = new_names

    # drop totals row
    bfm_prevYear_clean = bfm_prevYear_clean.drop([len(bfm_prevYear_clean)-1])

    dictOfDfs["bfm_prevYear_clean"] = bfm_prevYear_clean


# EXPORT TO CSV #############################################################

x = input("Do you want to export the EBF data and control variables to CSVs?\nEnter 'y' or 'n'.\n")

if x == 'y':
    #export underlying data
    for key in dictOfDfs.keys():
        df = dictOfDfs[key]
        df.to_csv(f"{save_path}/FY{str(year)}_{key}.csv", index=False) # changed for mac "/"
        
    #export control variables
    for key in cv_dict.keys():
        df = cv_dict[key]
        #print(key)
        df.to_csv(f"{save_path}/FY{str(year)}_{key}_controlvariable.csv", index=False)
        
    for key in tier_dict.keys():
        df = tier_dict[key]
        df.to_csv(f"{save_path}/FY{str(year)}_{key}_tier.csv", index=False)
