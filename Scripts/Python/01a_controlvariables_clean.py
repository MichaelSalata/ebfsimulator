# -*- coding: utf-8 -*-
"""
Created on Thu Jul 20 15:49:34 2023

@author: Micaelan Valesky
"""

import pandas as pd

# Set options
pd.options.display.float_format = '{:.2f}'.format

# Load the Excel file
file_path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\EBFUnlocked_2023-07-20.xlsx"

# FUNCTIONS ##################################################################
def cleanSet(df, newnames, colDropIdx):
    df = df.drop(df.columns[colDropIdx:], axis=1)
    df.columns = newnames
    return df

#name : (sheet_name, skiprows, nrows), column names
excel_data_loc = {
    "protoschool" : ((2, 2, 3),["prototypical_school", "ideal_size"]),
    "avgsalary"   : ((2, 7, 4),["grade", "core_teacher", "guidance_counselor", "social_worker",
                            "school_psychologist", "librarian_mediaspecialist", "school_nurse",
                            "principal", "assistant_principal"]),
    "assumedsalary" : ((2, 13, 4),["grade", "school_site_staff", "noninstruction_assistant"] ),
    "CIclasssize" : ((2, 20, 3),["grade", "li", "nonli"]),
    "CIinvestments" : ((2, 26, 4),["grade", "specialists_per_of_coreteachers", "instructional_facilitators",
                                  "core_intervention_teacher", "guidance_counselor", "nurse", "supervisory_aide",
                                  "librarian", "librarian_aide", "principal", "assistant_principal", "school_site_staff"]),
    "CIsubsalary" : ((2, 32, 4),["subtype", "daily_salary"]),
    "PSIperstudent" : ((2, 41, 4),["grade", "gifted", "professional_development", "instructional_material",
                                       "assessments", "tech", "student_activities"]),
    "PSIcentralserv" : ((2, 47, 3),["grade", "maint_ops", "central_office", "employee_benefits",
                                           "employee_benefits_central", "employee_benefits_maint_ops"]),
    "AIlowincome" : ((2, 56, 4),["grade", "intervention_teacher", "pupil_support",
                                         "extended_day_teacher", "summerschool_teacher"]),
    "AIenglearn" : ((2, 63, 4),["grade", "intervention_teacher", "pupil_support",
                                         "extended_day_teacher", "summerschool_teacher",
                                         "english_learner_core_teacher"]),
    "AIsped" : ((2, 70, 4),["grade", "sped_core_teacher", "instructional_assistant", "pyschologist"])}

df_dict = {}

for name, params in excel_data_loc.items():
    (sheet_name, skiprows, nrows), col_names = params
    num_cols = len(col_names)
    
    tmpdf = pd.read_excel(file_path,
                            sheet_name=sheet_name,
                            skiprows=skiprows,
                            nrows=nrows)
    tmpdf = tmpdf.drop(tmpdf.columns[num_cols:], axis=1)
    tmpdf.columns = col_names
    
    df_dict[name] = tmpdf

# this
# f(il_fy23_cvs_assumedsalary_raw)
# is the same as
# f(df_dict["assumedsalary"])
# if we need to use old names
# il_fy23_cvs_assumedsalary_raw = df_dict["assumedsalary"]
# how to access things in dictframe
#   df_dict["protoschool"].loc[:,"ideal_size"]

# # Prototypical school #####################################################
# il_fy23_cvs_protoschool_raw = pd.read_excel(file_path, sheet_name=2, skiprows=2, nrows=3)

# # New column names
# names = ["prototypical_school", "ideal_size"]

# # Rename columns
# il_fy23_cvs_protoschool_raw.columns = names


# # Average salary variables ##################################################
# il_fy23_cvs_avgsalary_raw = pd.read_excel(file_path, sheet_name=2, skiprows=7, nrows=4)

# # Clean column names
# il_fy23_cvs_avgsalary_raw.columns = il_fy23_cvs_avgsalary_raw.columns.str.lower()

# # New column names
# names = ["grade", "core_teacher", "guidance_counselor", "social_worker",
#                        "school_psychologist", "librarian_mediaspecialist", "school_nurse",
#                        "principal", "assistant_principal"]

# # Rename columns
# il_fy23_cvs_avgsalary_raw.columns = names



# # Assumed salaries #####################################################
# il_fy23_cvs_assumedsalary_raw = pd.read_excel(file_path, sheet_name=2, skiprows=13, nrows=4)

# # New column names
# names = ["grade", "school_site_staff", "noninstruction_assistant"]

# il_fy23_cvs_assumedsalary_raw = cleanSet(il_fy23_cvs_assumedsalary_raw,
#                                          names,
#                                          len(names))


# # Core investments - class size #############################################
# il_fy23_cvs_core_class_size_raw = pd.read_excel(file_path, sheet_name=2, skiprows=20, nrows=3)

# # New column names
# names = ["grade", "li", "nonli"]

# il_fy23_cvs_core_class_size_raw = cleanSet(il_fy23_cvs_core_class_size_raw,
#                                            names,
#                                            len(names))


# # Core investments - investments (students to 1 fte) ###########################
# il_fy23_cvs_core_investments_raw = pd.read_excel(file_path, sheet_name=2, skiprows=26, nrows=4)

# # New column names
# names = ["grade", "specialists_per_of_coreteachers", "instructional_facilitators",
#                               "core_intervention_teacher", "guidance_counselor", "nurse", "supervisory_aide",
#                               "librarian", "librarian_aide", "principal", "assistant_principal", "school_site_staff"]

# il_fy23_cvs_core_investments_raw = cleanSet(il_fy23_cvs_core_investments_raw,
#                                             names,
#                                             len(names))


# # Core investments - substitute teacher daily salary ##########################
# il_fy23_cvs_core_subsalary_raw = pd.read_excel(file_path, sheet_name=2, skiprows=32, nrows=4)

# # New column names
# names = ["subtype", "daily_salary"]

# il_fy23_cvs_core_subsalary_raw = cleanSet(il_fy23_cvs_core_subsalary_raw,
#                                           names,
#                                           len(names))

# # Per student investments - investments per student #########################
# il_fy23_cvs_perstudent_investment_perstudent_raw = pd.read_excel(file_path, sheet_name=2, skiprows=41, nrows=4)


# # New column names
# names = ["grade", "gifted", "professional_development", "instructional_material",
#                                    "assessments", "tech", "student_activities"]

# il_fy23_cvs_perstudent_investment_perstudent_raw = cleanSet(il_fy23_cvs_perstudent_investment_perstudent_raw,
#                                                             names,
#                                                             len(names))


# # Per student investments - central services ###############################
# il_fy23_cvs_perstudent_centralservices_raw = pd.read_excel(file_path, sheet_name=2, skiprows=47, nrows=3)

# # New column names
# names = ["grade", "maint_ops", "central_office", "employee_benefits",
#                                        "employee_benefits_central", "employee_benefits_maint_ops"]

# il_fy23_cvs_perstudent_centralservices_raw = cleanSet(il_fy23_cvs_perstudent_centralservices_raw,
#                                                       names,
#                                                       len(names))


# # Additional investments - low income #######################################
# il_fy23_cvs_additionalinvestment_li_raw = pd.read_excel(file_path, sheet_name=2, skiprows=56, nrows=4)

# # New column names
# names = ["grade", "intervention_teacher", "pupil_support",
#                                      "extended_day_teacher", "summerschool_teacher"]

# il_fy23_cvs_additionalinvestment_li_raw = cleanSet(il_fy23_cvs_additionalinvestment_li_raw,
#                                                    names,
#                                                    len(names))


# # Additional investments - english learner ##################################
# il_fy23_cvs_additionalinvestment_el_raw = pd.read_excel(file_path, sheet_name=2, skiprows=63, nrows=4)

# # New column names
# names = ["grade", "intervention_teacher", "pupil_support",
#                                      "extended_day_teacher", "summerschool_teacher",
#                                      "english_learner_core_teacher"]

# il_fy23_cvs_additionalinvestment_el_raw = cleanSet(il_fy23_cvs_additionalinvestment_el_raw,
#                                                    names,
#                                                    len(names))


# # Additional investments - special education ###############################
# il_fy23_cvs_additionalinvestment_sped_raw = pd.read_excel(file_path, sheet_name=2, skiprows=70, nrows=4)

# # New column names
# names = ["grade", "sped_core_teacher", "instructional_assistant", "pyschologist"]

# il_fy23_cvs_additionalinvestment_sped_raw = cleanSet(il_fy23_cvs_additionalinvestment_sped_raw,
#                                                      names,
#                                                      len(names))
