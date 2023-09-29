# -*- coding: utf-8 -*-
"""
Created on Mon Aug  7 10:57:33 2023

@author: Micaelan Valesky
"""

# THIS IS A COPY OF THE CORE INVESTMENT CALC
# will use this as a playground for dash/plotly mods

import os
import pandas as pd
import numpy as np

#TODO: make this a list of strings later
#TODO: convert iloc to loc where possible, will be better for future proofing
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs\ILFY23"
files = os.listdir(path)

# FUNCTIONS #############################################################
def fteStaffCalc(emptyDict, investCVcolidx):
    gradestr2 = ['elem_pk_5', 'mid_6_8', 'hs_9_12']
    for i,gsi2 in enumerate(gradestr2):
        emptyDict[gsi2] = pd.DataFrame(np.floor((dfdict['enroll_all'].loc[:,f'enroll_school_{gsi2}']
                                                       / dfdict['CIinvestmentsCV'].iloc[i,investCVcolidx])*100)/100)
        emptyDict[gsi2] = emptyDict[gsi2].rename(columns={f'enroll_school_{gsi2}' : f'{gsi2}'})
    return emptyDict

def fteStaffCost(fteDict, CVdfname, CVColidx, outputColName):
    cost = pd.DataFrame(np.floor(((fteDict['elem_pk_5'].iloc[:,0] * dfdict[CVdfname].iloc[0,CVColidx])
                          + (fteDict['mid_6_8'].iloc[:,0] * dfdict[CVdfname].iloc[0,CVColidx])
                          + (fteDict['hs_9_12'].iloc[:,0] * dfdict[CVdfname].iloc[1,CVColidx]))*100)/100,
                                      columns = [outputColName])
    return cost


#read in all csv files, turn into a dictionary of dataframes
#need to sort all frames by distid, or else calcs get out of order
#   and wonky
dfdict = {}
for file in files:
    #read in file
    df = pd.read_csv(f"{path}\{file}")
    #trim '.csv' from file title
    keyname = file.removesuffix('.csv')
    #trim file names for ease of use
    if "il" in keyname:
        keyname = keyname.removeprefix('il_fy23_')
        df = df.sort_values(by='distid', ignore_index=True)
    if "clean" in keyname:
        keyname = keyname.removesuffix('_clean')
        df = df.sort_values(by='distid', ignore_index=True)
    if "controlvariable" in keyname:
        keyname = keyname.removesuffix('_controlvariable')
        keyname = f"{keyname}CV"
    
    dfdict[keyname] = df

# grab ID info - will merge calculations to this in the end
desc = dfdict['enroll_all'].loc[:,'distid':'orgtype']

#TODO: grab columns g:u from other sources (as seen on CI sheet)
#TODO: merge all calculation and descriptor columns into one frame
#TODO: make a function to minimize repetition in like calculations?

# FTE core teachers to students by grade - taking into account income
#   copying formula from EBF excel sheet
gradestrings = ['k_3', '4_8', '9_12']
fte_coreteacher = {}

# edit CIclasssizeCV and avgsalaryCV to have 4-8 rows
temp = pd.DataFrame(dfdict['CIclasssizeCV'].iloc[1,:]).T
dfdict['CIclasssizeCV'] = pd.concat([dfdict['CIclasssizeCV'], temp], ignore_index=True)

for i,gsi in enumerate(gradestrings):
    fte_coreteacher[gsi] =  pd.DataFrame(np.floor(((dfdict['enroll_li'][f'enroll_{gsi}_li'] /
                                     dfdict['CIclasssizeCV'].iloc[i,1]) +
                                    (dfdict['enroll_li'].loc[:,f'enroll_{gsi}_noli'] /
                                     dfdict['CIclasssizeCV'].iloc[i,2]))*100)/100,
                                       columns = [f'{gsi}'])

ct_k3 = fte_coreteacher['k_3'].loc[:,'k_3']
ct_48 = fte_coreteacher['4_8'].loc[:,'4_8']
ct_912 = fte_coreteacher['9_12'].loc[:,'9_12']

# Core teacher cost
coreteacher_cost = pd.DataFrame(np.floor(((ct_k3 * dfdict['avgsalaryCV'].iloc[0,1])
                                    + (ct_48 * dfdict['avgsalaryCV'].iloc[0,1])
                                    + (ct_912 * dfdict['avgsalaryCV'].iloc[1,1]))
                                    * 100) / 100, columns = ['coreteacher'])


# Specialist teacher cost
fte_spec_teach = pd.DataFrame(np.floor(((ct_k3 * dfdict['CIinvestmentsCV'].iloc[0,1])
                                        + (ct_48 * dfdict['CIinvestmentsCV'].iloc[1,1])
                                        + (ct_912 * dfdict['CIinvestmentsCV'].iloc[2,1]))
                                        * 100) / 100, columns = ['fte_spec_teach'])

# = fte_coreteacher['grade']*avgsalaryCV[0 or 1]*CIinvestmentsCV[0, 1, or 2]

spec_teach_cost = pd.DataFrame(np.floor(((ct_k3 * dfdict['avgsalaryCV'].iloc[0,1] * dfdict['CIinvestmentsCV'].iloc[0,1])
                                         + (ct_48 * dfdict['avgsalaryCV'].iloc[0,1] * dfdict['CIinvestmentsCV'].iloc[1,1])
                                         + (ct_912 * dfdict['avgsalaryCV'].iloc[1,1] * dfdict['CIinvestmentsCV'].iloc[2,1]))
                                        * 100) / 100, columns = ['SpecTeachCost'])

# FTE Instructional Facilitator
# making a function for this section, as the same math is repeated
fte_instruc_facil = {}
fte_instruc_facil = fteStaffCalc(fte_instruc_facil, 2)

#TODO: fix rounding settings for pandas

instruc_facil_cost = fteStaffCost(fte_instruc_facil, 'avgsalaryCV', 1, 'InstructFacilCost')
  
# FTE Core Intervention Teacher (tutor)
fte_tutor = {}
fte_tutor = fteStaffCalc(fte_tutor, 3)
tutor_cost = fteStaffCost(fte_tutor, 'avgsalaryCV', 1, 'TutorCost')

#TODO: remember to come back to the FTE for core investment
#   special population teacher positions

# FTE Guidance Counselor
fte_guide = {}
fte_guide = fteStaffCalc(fte_guide, 4)
guidance_cost = fteStaffCost(fte_guide, 'avgsalaryCV', 2, "GuidanceCounselorCost")

# FTE Nurse
fte_nurse = {}
fte_nurse = fteStaffCalc(fte_nurse, 5)
nurse_cost = fteStaffCost(fte_nurse, 'avgsalaryCV', 6, 'NurseCost')

# FTE Supervisory Aide
fte_super_aide = {}
fte_super_aide = fteStaffCalc(fte_super_aide, 6)
# function won't work for this one, uses assumed salaries instead of avg.
# TODO: rewrite cost function to account for this and other positions
#   in same boat
super_aide_cost = fteStaffCost(fte_super_aide, 'assumedsalaryCV', 2, "SupervisoryAideCost")

# FTE Librarian
fte_librarian = {}
fte_librarian = fteStaffCalc(fte_librarian, 7)
librarian_cost = fteStaffCost(fte_librarian, 'avgsalaryCV', 5, 'LibrarianCost')

# FTE Librarian Aide / Media Tech
fte_libaid_medtec = {}
fte_libaid_medtec = fteStaffCalc(fte_libaid_medtec, 8)
libaid_medtec_cost = fteStaffCost(fte_libaid_medtec, 'assumedsalaryCV', 2,
                                  'LibrarianAide_MediaTechCost')

# FTE Principal
fte_principal = {}
fte_principal = fteStaffCalc(fte_principal, 9)
principal_cost = fteStaffCost(fte_principal, 'avgsalaryCV', 7, 'PrincipalCost')

# FTE Assistant Principal
fte_asprincipal = {}
fte_asprincipal = fteStaffCalc(fte_asprincipal, 10)
asprincipal_cost = fteStaffCost(fte_asprincipal, 'avgsalaryCV', 8,
                                'AssistantPrincipalCost')

# FTE School Site Staff
fte_schsite = {}
fte_schsite = fteStaffCalc(fte_schsite, 11)
schsite_cost = fteStaffCost(fte_schsite, 'assumedsalaryCV', 1,
                            'SchoolSiteStaffCost')

# FTE for Core Investment "Teacher" Positions
fte_CIteachpos = (fte_coreteacher['k_3'].iloc[:,0] + fte_coreteacher['4_8'].iloc[:,0] +
                  fte_coreteacher['9_12'].iloc[:,0] + fte_nurse['elem_pk_5'].iloc[:,0] +
                  fte_nurse['hs_9_12'].iloc[:,0] + fte_nurse['mid_6_8'].iloc[:,0] +
                  fte_tutor['elem_pk_5'].iloc[:,0] + fte_tutor['hs_9_12'].iloc[:,0] +
                  fte_tutor['mid_6_8'].iloc[:,0] + fte_instruc_facil['elem_pk_5'].iloc[:,0] +
                  fte_instruc_facil['hs_9_12'].iloc[:,0] +
                  fte_instruc_facil['mid_6_8'].iloc[:,0])

# total cost - INCOMPLETE WITHOUT "TEACHER" POSITIONS
total = [asprincipal_cost.iloc[:,0], guidance_cost.iloc[:,0],
        instruc_facil_cost.iloc[:,0], libaid_medtec_cost.iloc[:,0],
        librarian_cost.iloc[:,0], nurse_cost.iloc[:,0],
        nurse_cost.iloc[:,0], principal_cost.iloc[:,0],
        schsite_cost.iloc[:,0], spec_teach_cost.iloc[:,0],
        super_aide_cost.iloc[:,0], tutor_cost.iloc[:,0],
        coreteacher_cost.iloc[:,0]]

# THIS IS AS MUCH AS CAN BE CODED BEFORE 'ADDITIONAL INVESTMENTS' CALCULATION
#   IS COMPLETE
    
























# let's make a list of all variable names we have thus far
# varnames = []
# for k,v in dfdict.items():
#     dfcols = list(dfdict[k].columns)
#     varnames.append((k,dfcols))

# for k,v in fte_coreteacher.items():
#     dfcols = list(fte_coreteacher[k].columns)
#     varnames.append((k,dfcols))
    
# for k,v in fte_instruc_facil.items():
#     dfcols = list(fte_instruc_facil[k].columns)
#     varnames.append((k,dfcols))

# for k,v in fte_tutor.items():
#     dfcols = list(fte_tutor[k].columns)
#     varnames.append((k,v,dfcols))


# varnames.append(('fte_spec_teach',list(fte_spec_teach.columns),
#                  'instruc_Facil_cost',list(instruc_facil_cost.columns),
#                  'spec_teach_cost',list(spec_teach_cost.columns)))

 





















































