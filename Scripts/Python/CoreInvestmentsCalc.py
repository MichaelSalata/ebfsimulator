# -*- coding: utf-8 -*-
"""
Created on Wed Jul 26 14:50:29 2023

@author: Micaelan Valesky
"""

import os
import pandas as pd
import numpy as np

#TODO: make this a list of strings later
path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs\ILFY23"
files = os.listdir(path)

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

#del df
# frames needed for this calc sheet:
    # classsize = dfdict["CIclasssizeCV"]
    # coreinvest = dfdict["CIinvestmentsCV"]
    # avgsalary = dfdict['avgsalaryCV']
    # subsalary = dfdict['CIsubsalaryCV']
    # enrollLI = dfdict['enroll_li']
    # enrollall = dfdict['il_fy23_enroll_all']

# grab ID info - will merge calculations to this in the end
desc = dfdict['enroll_all'].loc[:,'distid':'orgtype']

#TODO: grab columns g:u from other sources (as seen on CI sheet)
#TODO: merge all calculation and descriptor columns into one frame
#TODO: make a function to minimize repetition in like calculations?

# FTE core teachers to students by grade - taking into account income
#   copying formula from EBF excel sheet

# going to try to mark which groups of code are dependent upon each other,
#   for ease of modularizing eventually...
toCombine = []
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
    

#collecting frames in a list to merge later
toCombine.append(fte_coreteacher['k_3'])
toCombine.append(fte_coreteacher['4_8'])
toCombine.append(fte_coreteacher['9_12'])

ct_k3 = fte_coreteacher['k_3'].loc[:,'k_3']
ct_48 = fte_coreteacher['4_8'].loc[:,'4_8']
ct_912 = fte_coreteacher['9_12'].loc[:,'9_12']

# Core teacher cost
coreteacher = pd.DataFrame(np.floor(((ct_k3 * dfdict['avgsalaryCV'].iloc[0,1])
                                    + (ct_48 * dfdict['avgsalaryCV'].iloc[0,1])
                                    + (ct_912 * dfdict['avgsalaryCV'].iloc[1,1]))
                                    * 100) / 100, columns = ['coreteacher'])

toCombine.append(coreteacher)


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

toCombine.append(fte_spec_teach)
toCombine.append(spec_teach_cost)

# FTE Instructional Facilitator
# making a function for this section, as the same math is repeated
def fteStaffCalc(emptyDict, CVcolidx):
    gradestr2 = ['elem_pk_5', 'mid_6_8', 'hs_9_12']
    for i,gsi2 in enumerate(gradestr2):
        emptyDict[gsi2] = pd.DataFrame(np.floor((dfdict['enroll_all'].loc[:,f'enroll_school_{gsi2}']
                                                       / dfdict['CIinvestmentsCV'].iloc[i,CVcolidx])*100)/100)
        emptyDict[gsi2] = emptyDict[gsi2].rename(columns={f'enroll_school_{gsi2}' : f'{gsi2}'})
    return emptyDict

fte_instruc_facil = {}
fte_instruc_facil = fteStaffCalc(fte_instruc_facil, 2)

#make a function for calculating total cost per staff type
#TODO: fix rounding settings for pandas
def fteStaffCost(fteDict, avgsalCVColidx, outputColName):
    cost = pd.DataFrame(np.floor(((fteDict['elem_pk_5'].iloc[:,0] * dfdict['avgsalaryCV'].iloc[0,avgsalCVColidx])
                          + (fteDict['mid_6_8'].iloc[:,0] * dfdict['avgsalaryCV'].iloc[0,avgsalCVColidx])
                          + (fteDict['hs_9_12'].iloc[:,0] * dfdict['avgsalaryCV'].iloc[1,avgsalCVColidx]))*100)/100,
                                      columns = [outputColName])
    return cost

instruc_facil_cost = fteStaffCost(fte_instruc_facil, 1, 'InstructFacilCost')
  
# FTE Core Intervention Teacher (tutor)
fte_tutor = {}
fte_tutor = fteStaffCalc(fte_tutor, 3)

#TODO: remember to come back to the FTE for core investment
#   teacher positions

# FTE Guidance Counselor
fte_guide = {}


# let's make a list of all variable names we have thus far
# inputs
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

 





















































