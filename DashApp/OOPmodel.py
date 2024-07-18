# -*- coding: utf-8 -*-
"""
Created on Tue Aug 15 13:58:20 2023

@author: Micaelan Valesky
"""

import pandas as pd
import numpy as np
import os
# import re
# from decimal import Decimal, getcontext
import math
from scipy.optimize import minimize_scalar
from scipy.optimize import root_scalar
from scipy import optimize
from scipy.stats import norm
import matplotlib.pyplot as plt
# set decimal precision to 15 to match excel
#getcontext().prec = 15

absolutePath = os.path.dirname(os.path.realpath('__file__'))
relPath = r'..\Data\CleanData\Inputs\DistrictLevel'
path = os.path.join(absolutePath, relPath)
folders = os.listdir(path)

#TODO: combine the codes that create the cvdfdict and sourcedf into one
#   getData function, then add logic to differentiate sets into separate years
#   Then, controlvar and coreInvestments should still work as-is. Should spot-
#   check to make sure all self.loc[] attributes have the same locs across
#   years.
# Will need to bake in a way to filter by year in dashMain callbacks?
# maybe slap all source data and cvdfdicts in respective dictionaries,
# separated by year? Then use dict[year] where needed in class initiations
# can concat vertically when looking at multi-year data in dashMain

# jk, I'm going to include a year variable and separate by year in a dict.
# slap years on at the end with the descriptive info?

# keeping this up top, as I'll copy/paste it a lot for testing
# cv_base = controlvar(cvdfdict_all['FY2023_CV'])
# AI_base = additionalInvestments(cv_base, sourcedf_all['FY2023_source'])
# CI_base = coreInvestments(cv_base, sourcedf_all['FY2023_source'], AI_base.SubTCDfte, AI_base.IAfte_sp.loc[:,'count_FTE'])
# PSI_base = perStudInvest(cv_base, sourcedf_all['FY2023_source'], CI_base.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI_base.tot_cost, 2023)
# BC1_base = baseCalc1(cv_base, sourcedf_all['FY2023_source'],CI_base.tot_cost.loc[:,'total_cost'], AI_base.tot_cost,PSI_base.tot_cost_cwi, PSI_base.tot_cost_nocwi)
# LCT_base = LCT(cvdfdict_all['FY2023_CV'], sourcedf_all['FY2023_source'], BC1_base.final_ad_target, BC1_base.final_ad_targ_perstud, 2023)
# BC2_base = baseCalc2(sourcedf_all['FY2023_source'], tierdict_all['FY2023_tier'], LCT_base.bfm, LCT_base.fin_adj_lct, LCT_base.fin_res, LCT_base.fin_perc_ad, BC1_base.final_ad_target, LCT_base.lcp, 2023)


# MAKE DICTIONARIES OF DATA
cvdfdict_all = {}

for folder in folders:
    tempdict = {}
    files = os.listdir(f'{path}\{folder}')
    year = folder[4:6]
    rootkey = f'FY20{year}_CV'
    for file in files:
    #read in cv files
        if "controlvariable" in file:
            df = pd.read_csv(f"{path}\{folder}\{file}")
            #trim file title
            keyname = file.removesuffix('_controlvariable.csv')
            keyname = keyname.removeprefix(f'FY20{year}_')
            keyname = f"{keyname}CV"
            #slap that in a dict, then put that dict in a dict
            
            tempdict[keyname] = df
            
        cvdfdict_all[rootkey] = tempdict
        
sourcedf_all = {}

for folder in folders:
    tempdict = {}
    files = os.listdir(f'{path}\{folder}')
    year = folder[4:6]
    #make dictionary key based on that year
    rootkey = f'FY20{year}_source'
   
    for file in files:
        #print(file)
        #read in only source data files
        if ("clean" in file) | ('techFund' in file):
            df = pd.read_csv(f"{path}\{folder}\{file}")
            #trim file title
            keyname = file.removesuffix('_clean.csv')
            keyname = keyname.removesuffix('.csv')
            keyname = keyname.removeprefix(f'FY20{year}_')
            if "il_" in keyname:
                keyname = keyname.removeprefix(f"il_fy{year}_")
            #sort by ID
            
            df = df.sort_values(by='distid', ignore_index=True)
            #make dict for big dictionary
            
            tempdict[keyname] = df
            
            #slap that dict in a dict
            
        sourcedf_all[rootkey] = tempdict

# make a dictionary of tier funding-related variables
tierdict_all = {}
for folder in folders:
    tempdict = {}
    files = os.listdir(f'{path}\{folder}')
    year = folder[4:6]
    rootkey = f'FY20{year}_tier'
    for file in files:
    #read in tier files
        if "tier" in file:
            df = pd.read_csv(f"{path}\{folder}\{file}")
            #trim file title
            keyname = file.removesuffix('_tier.csv')
            keyname = keyname.removeprefix(f'FY20{year}_')
            keyname = f"{keyname}"
            #slap that in a dict, then put that dict in a dict
            
            tempdict[keyname] = df
            
        tierdict_all[rootkey] = tempdict
#TODO: incorporate funding allocation calculations, 'cause Chris
# pointed out a flaw and now I have more work to do
        
#adding "1 = FY 22 % of Adequacy < 90%" column from PSI
relPath = r"..\Data\RawData\EBFCalcWorkbooks\EBFUnlocked_2023-07-20.xlsx"
path = os.path.join(absolutePath, relPath)
# sourcedf_all['FY2023_source']['adequacy<90'] = ((pd.read_excel(path,
#                                                              sheet_name='Per Student Investments',
#                                                              skiprows=5,
#                                                              usecols="A,BM")).sort_values(by='District ID')).rename(columns={'District ID' : 'distid',
#                                                                                                                             '1 = FY 22 % of Adequacy < 90%' : 'adequacy<90'})

class controlvar():
    

    def __init__(self, cvdf):
        # class size variables #############################
        self.classsizek_3_li = cvdf['CIclasssizeCV'].iloc[0,1]
        self.classsizek_3_noli = cvdf['CIclasssizeCV'].iloc[0,2]
        self.classsize4_8_li = cvdf['CIclasssizeCV'].iloc[1,1]
        self.classsize4_8_noli = cvdf['CIclasssizeCV'].iloc[1,2]
        self.classsize9_12_li = self.classsize4_8_li
        self.classsize9_12_noli = self.classsize4_8_noli
        
        # prototypical school variables ####################
        self.protoschpk_5 = cvdf['protoschoolCV'].iloc[0,1]
        self.protosch6_8 = cvdf['protoschoolCV'].iloc[1,1]
        self.protosch9_12 = cvdf['protoschoolCV'].iloc[2,1]   
        
        # CI investments variables #########################
        #   Instructional Facilitator
        self.IFinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,2],
                              'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,2],
                              'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,2]}
        
        #   Specialists percent of core teachers
        self.SPinvestments = {"elem_pk_5" : cvdf['CIinvestmentsCV'].iloc[0,1],
                              'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,1,],
                              'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,1]}
        
        #   Core Intervention Teacher
        self.CITinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,3],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,3],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,3]}
        
        #   Guidance Counselor
        self.GCinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,4],
                              'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,4],
                              'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,4]}
        # self.GCinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,4]
        # self.GCinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,4]
        # self.GCinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,4]
        
        #   Nurse
        self.Nurinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,5],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,5],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,5]}
        
        #   Supervisory Aide
        self.SuAinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,6],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,6],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,6]}
        
        #   Librarian
        self.Libinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,7],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,7],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,7]}
        
        #   Librarian Aide
        self.LibAinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,8],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,8],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,8]}
        
        #   Principal
        self.Prininvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,9],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,9],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,9]}
        
        #   Assistant Principal
        self.APinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,10],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,10],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,10]}
        
        #   School Site Staff
        self.SSSinvestments = {'elem_pk_5' : cvdf['CIinvestmentsCV'].iloc[0,11],
                               'mid_6_8' : cvdf['CIinvestmentsCV'].iloc[1,11],
                               'hs_9_12' : cvdf['CIinvestmentsCV'].iloc[2,11]}
        
        #   Substitute Teacher Average Daily Salary
        self.SubTeachAvgSalary = {'k_12_teach' : cvdf['CIsubsalaryCV'].iloc[0,1],
                                  'k_12_IA' : cvdf['CIsubsalaryCV'].iloc[1,1],
                                  'sub_perc_days' : cvdf['CIsubsalaryCV'].iloc[2,1]}
        
        # AVERAGE SALARY VARIALBES #########################
        # for ease of calling later, there is some redundancy here
        #   avg salary is binned as k-8, 9-12, though calcs are based on
        #   either pk-5, 6-8, 9-12. Redundancy in attributes here is
        #   easier for looping later, and comp time for this is miniscule
        #   TODO: REMEMBER THIS NOTE WHEN MAKING SLIDERS/FILTERS
        #   EVEN IF PK IS IN VARIABLE NAME, IS NOT INCLUDED IN SALARY AVG
        
        #   Core Teacher
        self.CTavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,1],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,1],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,1],
                            'sub_k_12' : cvdf['avgsalaryCV'].iloc[2,1]}
        
        #   Guidance Counselor
        self.GCavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,2],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,2],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,2]}
        
        #   Social Worker
        self.SWavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,3],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,3],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,3]}
        
        #   School Psychologist
        self.Psychavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,4],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,4],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,4],
                            'sub_k_12' : cvdf['avgsalaryCV'].iloc[2,4]}
        
        #   Librarian / Media Specialist
        self.LibMedavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,5],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,5],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,5]}
        
        #   Nurse
        self.Nuravgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,6],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,6],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,6]}
        
        #   Principal
        self.Prinavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,7],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,7],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,7]}
        
        #   Assistant Principal
        self.APavgsalary = {'elem_pk_5' : cvdf['avgsalaryCV'].iloc[0,8],
                            'mid_6_8' : cvdf['avgsalaryCV'].iloc[0,8],
                            'hs_9_12' : cvdf['avgsalaryCV'].iloc[1,8]}
        
        
        # ASSUMED SALARY ####################################################
        #   School Site Staff
        self.SSSassumedsalary = {'elem_pk_5' : cvdf['assumedsalaryCV'].iloc[0,1],
                            'mid_6_8' : cvdf['assumedsalaryCV'].iloc[0,1],
                            'hs_9_12' : cvdf['assumedsalaryCV'].iloc[1,1]}
        
        #   Non-Instructional Assistant and Instructional Assistant
        self.IAassumedsalary = {'elem_pk_5' : cvdf['assumedsalaryCV'].iloc[0,2],
                            'mid_6_8' : cvdf['assumedsalaryCV'].iloc[0,2],
                            'hs_9_12' : cvdf['assumedsalaryCV'].iloc[1,2],
                            'sub_k_12' : cvdf['assumedsalaryCV'].iloc[2,2]}
        
        
        # ADDITIONAL INVESTMENTS STUDENT TO 1 FTE ############################
        self.AIlowincome = {'intervention' : cvdf['AIlowincomeCV'].iloc[0,1],
                            'pupil_support' : cvdf['AIlowincomeCV'].iloc[0,2],
                            'ext_day' : cvdf['AIlowincomeCV'].iloc[0,3],
                            'summer_sch' : cvdf['AIlowincomeCV'].iloc[0,4],
                            'inter_pupsup_conpov_1' : 115,
                            'inter_pupsup_conpov_2' : 105,
                            'extday_sumsch_conpov_1' : 110,
                            'extday_sumsch_conpov_2' : 101}
        
        self.AIenglearn = {'intervention' : cvdf['AIenglearnCV'].iloc[0,1],
                           'pupil_support' : cvdf['AIenglearnCV'].iloc[0,2],
                           'ext_day' : cvdf['AIenglearnCV'].iloc[0,3],
                           'summer_sch' : cvdf['AIenglearnCV'].iloc[0,4],
                           'el_core' : cvdf['AIenglearnCV'].iloc[0,5]}
        
        self.AIsped = {'sp_core' : cvdf['AIspedCV'].iloc[0,1],
                       'instruct_assist' : cvdf['AIspedCV'].iloc[0,2],
                       'sp_psych' : cvdf['AIspedCV'].iloc[0,3]}
        
        
        # PER STUDENT INVESTMENTS ############################################
        self.PSIgifted = {'elem' : cvdf['PSIperstudentCV'].iloc[0,1],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,1],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,1]}
        
        self.PSIprofdev = {'elem' : cvdf['PSIperstudentCV'].iloc[0,2],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,2],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,2]}
        
        self.PSIim = {'elem' : cvdf['PSIperstudentCV'].iloc[0,3],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,3],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,3]}
        
        self.PSIassess = {'elem' : cvdf['PSIperstudentCV'].iloc[0,4],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,4],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,4]}
        
        self.PSItech = {'elem' : cvdf['PSIperstudentCV'].iloc[0,5],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,5],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,5]}
        
        self.PSIactiv = {'elem' : cvdf['PSIperstudentCV'].iloc[0,6],
                          'mid' : cvdf['PSIperstudentCV'].iloc[1,6],
                          'hs' : cvdf['PSIperstudentCV'].iloc[2,6]}
        
        self.PSICentMO = {'elem' : cvdf['PSIcentralservCV'].iloc[0,1],
                               'mid' : cvdf['PSIcentralservCV'].iloc[1,1],
                               'hs' : cvdf['PSIcentralservCV'].iloc[2,1]}
        
        self.PSICentCO = {'elem' : cvdf['PSIcentralservCV'].iloc[0,2],
                          'mid' : cvdf['PSIcentralservCV'].iloc[1,2],
                          'hs' : cvdf['PSIcentralservCV'].iloc[2,2]}
        
        self.PSICentEB = {'elem' : cvdf['PSIcentralservCV'].iloc[0,3],
                          'mid' : cvdf['PSIcentralservCV'].iloc[1,3],
                          'hs' : cvdf['PSIcentralservCV'].iloc[2,3]}
        
        self.PSICentEBC = {'elem' : cvdf['PSIcentralservCV'].iloc[0,4],
                          'mid' : cvdf['PSIcentralservCV'].iloc[1,4],
                          'hs' : cvdf['PSIcentralservCV'].iloc[2,4]}
        
        self.PSICentEBMO = {'elem' : cvdf['PSIcentralservCV'].iloc[0,5],
                          'mid' : cvdf['PSIcentralservCV'].iloc[1,5],
                          'hs' : cvdf['PSIcentralservCV'].iloc[2,5]}

# maybe I should make each control var type a subclass, inheriting cvdf['table'],
#   and just setting the iloc?

class coreInvestments():
    
    def __init__(self, cvobject, sourceData, AIsubTCD, AIfteIA):
        self.cv = cvobject
        self.source = sourceData

        # FTE for special population "teacher" positions
        self.CIsubTCDfte = AIsubTCD
        self.CIIAfte = AIfteIA

        # will need to add attributes for FTE CI "teacher" positions,
        # FTE special population "teacher" positions, FTE for instructional assistant positions,
        # Substitute Teacher cost, Total Cost, and Total Salary Cost
        #   all of these are dependent upon Additional Investments
        
        def fteStaffCalc(emptyDict, selfInvestPrefix):
            gradestr2 = ['elem_pk_5', 'mid_6_8', 'hs_9_12']
            
            for i,gsi2 in enumerate(gradestr2):
                emptyDict[gsi2] = pd.DataFrame(np.floor((self.source['enroll_all'].loc[:,f'enroll_school_{gsi2}'] / selfInvestPrefix[f'{gsi2}'])*100)/100)
                emptyDict[gsi2] = emptyDict[gsi2].rename(columns={f'enroll_school_{gsi2}' : f'{gsi2}'})
            return emptyDict # no longer empty, despite name

        def fteStaffCost(fteDict, selfSalaryPrefix, outputColName):
            """
            

            Parameters
            ----------
            fteDict : dict
                DESCRIPTION.
            CVSalType : attribute
                Either 'self.[position prefix]avgsalary' or 'self.[position prefix]assumedsalary'.
                E.g. -> 'CTavgsalary' or 'schSiteStaffassumedsalary'
            outputColName : str
                Name of the output column. E.g. -> 'LibrarianCost'.

            Returns
            -------
            cost : pd dataframe
                Single column dataframe of position's cost across schools.

            """
            
            cost = pd.DataFrame(np.floor(((fteDict['elem_pk_5'].iloc[:,0] * selfSalaryPrefix['elem_pk_5'])# dfdict[CVdfname].iloc[0,CVColidx])
                                  + (fteDict['mid_6_8'].iloc[:,0] * selfSalaryPrefix['mid_6_8'])
                                  + (fteDict['hs_9_12'].iloc[:,0] * selfSalaryPrefix['hs_9_12']))*100)/100,
                                              columns = [outputColName])
            return cost
        
        
        
        gradestrings = ['k_3', '4_8', '9_12']
        fte_coreteacher = {}
        
        # WHAT DOES THIS CALCULATION DO?
        #   -> floor((LI calculated total from enroll-li[li] of respective grade window DIVIDED BY
        #       class size of that li grade window) PLUS (non-LI ase from
        #       enroll-li[noli] of grade window DIVIDED by class size of grade window)
        #       MULTIPLIED BY 100) DIVIDED BY 100
        LIcv = [self.cv.classsizek_3_li, self.cv.classsize4_8_li, self.cv.classsize9_12_li]
        nonLIcv = [self.cv.classsizek_3_noli, self.cv.classsize4_8_noli, self.cv.classsize9_12_noli]
        
        for i,gsi in enumerate(gradestrings):
            fte_coreteacher[gsi] =  pd.DataFrame(np.floor(((self.source['enroll_li'][f'enroll_{gsi}_li'] / LIcv[i]) +
                                            (self.source['enroll_li'].loc[:,f'enroll_{gsi}_noli'] / nonLIcv[i]))*100)/100,
                                                columns = [f'{gsi}'])

        self.CTfte = fte_coreteacher
        # Core teacher cost
        self.CTcost = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary['elem_pk_5'])
                                            + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary['mid_6_8'])
                                            + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary['hs_9_12']))
                                            * 100) / 100, columns = ['coreteacher'])


        # Specialist teacher FTE
        self.SPfte = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.SPinvestments['elem_pk_5'])
                                                + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.SPinvestments['mid_6_8'])
                                                + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.SPinvestments['hs_9_12']))
                                                * 100) / 100, columns = ['fte_spec_teach'])

        # = fte_coreteacher['grade']*avgsalaryCV[0 or 1]*CIinvestmentsCV[0, 1, or 2]
        # Specialist teacher cost
        self.SPcost = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary['elem_pk_5'] * self.cv.SPinvestments['elem_pk_5'])
                                                  + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary['mid_6_8'] * self.cv.SPinvestments['mid_6_8'])
                                                  + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary['hs_9_12'] * self.cv.SPinvestments['hs_9_12']))
                                                * 100) / 100, columns = ['SpecTeachCost'])
        
        # FTE Instructional Facilitator
        # making a function for this section, as the same math is repeated
        fte_instruc_facil = {}
        self.IFfte = fteStaffCalc(fte_instruc_facil, self.cv.IFinvestments)

        #TODO: fix rounding settings for pandas

        self.IFcost = fteStaffCost(self.IFfte, self.cv.CTavgsalary,
                                   'InstructFacilCost')
          
        # FTE Core Intervention Teacher (tutor)
        fte_tutor = {}
        self.TUTfte = fteStaffCalc(fte_tutor, self.cv.CITinvestments)
        self.TUTcost = fteStaffCost(self.TUTfte, self.cv.CTavgsalary, 'TutorCost')

        # FTE Guidance Counselor
        fte_guide = {}
        self.GCfte = fteStaffCalc(fte_guide, self.cv.GCinvestments)
        self.GCcost = fteStaffCost(self.GCfte, self.cv.GCavgsalary, "GuidanceCounselorCost")

        # FTE Nurse
        fte_nurse = {}
        self.Nurfte = fteStaffCalc(fte_nurse, self.cv.Nurinvestments)
        self.Nurcost = fteStaffCost(self.Nurfte, self.cv.Nuravgsalary, 'NurseCost')

        # FTE Supervisory Aide
        fte_super_aide = {}
        self.SuAfte = fteStaffCalc(fte_super_aide, self.cv.SuAinvestments)
        self.SuAcost = fteStaffCost(self.SuAfte, self.cv.IAassumedsalary, "SupervisoryAideCost")

        # FTE Librarian
        fte_librarian = {}
        self.Libfte = fteStaffCalc(fte_librarian, self.cv.Libinvestments)
        self.Libcost = fteStaffCost(self.Libfte, self.cv.LibMedavgsalary, 'LibrarianCost')

        # FTE Librarian Aide / Media Tech
        fte_libaid_medtec = {}
        self.LibAfte = fteStaffCalc(fte_libaid_medtec, self.cv.LibAinvestments)
        self.LibAcost = fteStaffCost(self.LibAfte, self.cv.IAassumedsalary,
                                          'LibrarianAide_MediaTechCost')

        # FTE Principal
        fte_principal = {}
        self.Prinfte = fteStaffCalc(fte_principal, self.cv.Prininvestments)
        self.Princost = fteStaffCost(self.Prinfte, self.cv.Prinavgsalary, 'PrincipalCost')

        # FTE Assistant Principal
        fte_asprincipal = {}
        self.APfte = fteStaffCalc(fte_asprincipal, self.cv.APinvestments)
        self.APcost = fteStaffCost(self.APfte, self.cv.APavgsalary,
                                        'AssistantPrincipalCost')

        # FTE School Site Staff
        fte_schsite = {}
        self.SSSfte = fteStaffCalc(fte_schsite, self.cv.SSSinvestments)
        self.SSScost = fteStaffCost(self.SSSfte, self.cv.SSSassumedsalary,
                                    'SchoolSiteStaffCost')
        

        # FTE for Core Investment "Teacher" Positions
        self.CIteachfte = pd.Series(np.sum([self.CTfte['k_3'].loc[:,'k_3'],
                            self.CTfte['4_8'].loc[:,'4_8'],
                            self.CTfte['9_12'].loc[:,'9_12'],
                            self.SPfte.loc[:,'fte_spec_teach'],
                            self.IFfte['elem_pk_5'].loc[:,'elem_pk_5'],
                            self.IFfte['mid_6_8'].loc[:,'mid_6_8'],
                            self.IFfte['hs_9_12'].loc[:,'hs_9_12'],
                            self.TUTfte['elem_pk_5'].loc[:,'elem_pk_5'],
                            self.TUTfte['mid_6_8'].loc[:,'mid_6_8'],
                            self.TUTfte['hs_9_12'].loc[:,'hs_9_12'],
                            self.Nurfte['elem_pk_5'].loc[:,'elem_pk_5'],
                            self.Nurfte['mid_6_8'].loc[:,'mid_6_8'],
                            self.Nurfte['hs_9_12'].loc[:,'hs_9_12']],axis=0),
                                    name='allCoreTeach_fte')

        # Substitute Teacher cost
        self.Subcost = pd.Series(np.floor(((((self.CIteachfte + self.CIsubTCDfte) *
                                   self.cv.SubTeachAvgSalary['sub_perc_days']) *
                                  self.cv.SubTeachAvgSalary['k_12_teach']) +
                                 ((self.CIIAfte * self.cv.SubTeachAvgSalary['sub_perc_days']) *
                                  self.cv.SubTeachAvgSalary['k_12_IA'])) * 100) / 100,
                                 name='substitute_cost')

        # Total Cost
        self.tot_cost = pd.Series(np.sum([self.APcost.iloc[:,0], self.GCcost.iloc[:,0],
                self.IFcost.iloc[:,0], self.LibAcost.iloc[:,0],
                self.Libcost.iloc[:,0], self.Nurcost.iloc[:,0],
                self.Princost.iloc[:,0], self.Subcost,
                self.SSScost.iloc[:,0], self.SPcost.iloc[:,0],
                self.SuAcost.iloc[:,0], self.TUTcost.iloc[:,0],
                self.CTcost.iloc[:,0]], axis=0),
                                  name='total_cost')
        
        self.tot_sal_cost_nosub = pd.Series(self.tot_cost - self.Subcost,
                                            name='total_cost_no_sub')
        
        # #merge dist id and dist name to attributes
        attributes = vars(self)
        #TODO: add years to distDescriptors based on dict key for set
        #   undergoing calculation
        distDescriptors = self.source['enroll_all'].iloc[:,0:2]
        for key in attributes.keys():
            if key in ('cv','source'):
                continue
            if type(attributes[key]) is dict:
                for i in attributes[key].keys():
                    attributes[key][i] = pd.merge(distDescriptors,
                                                  attributes[key][i],
                                                  left_index=True,
                                                  right_index=True)
            elif key != 'cv' and key != 'source':# and key != 'CIsubTCDfte' and key != 'CIIAfte':
                attributes[key] = pd.merge(distDescriptors,
                                            attributes[key],
                                            left_index=True,
                                            right_index=True)
                
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                if key in ['CIIAfte','CTcost']:
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
                    
        self.df_full = df_full.copy()
        # tomerge = []
        # for key in attributes.keys():
        #     if key in ('cv','source'):
        #         continue
        #     if type(attributes[key]) is dict:
        #         for i in attributes[key].keys():
        #             colname = list(attributes[key][i].columns)
        #             newcolname = f'{key}_{colname[0]}'
        #             attributes[key][i] = attributes[key][i].rename(columns={f'{colname}' : newcolname})
        #             tomerge.append(attributes[key][i])
        #             # attributes[key][i] = pd.merge(distDescriptors,
        #             #                               attributes[key][i],
        #             #                               left_index=True,
        #             #                               right_index=True)
        #             #attributes[key][i] = attributes[key][i].rename(columns={f'{collist[-1]}' : newcolname})
        #     elif key != 'cv' and key != 'source':# and key != 'CIsubTCDfte' and key != 'CIIAfte':
        #         tomerge.append(attributes[key])
        #         #     attributes[key] = pd.merge(distDescriptors,
        #     #                                 attributes[key],
        #     #                                 left_index=True,
        #     #                                 right_index=True)

    


#TODO: DECIDE HOW TO INIT CALCS; CHOOSE MOST RECENT YEAR?
# basecv = controlvar(cvdfdict)
# initCI = coreInvestments(basecv, sourcedf)
# mutableCI = coreInvestments(basecv, sourcedf)

#TODO: REMEMBER TO MERGE / DO ALL CALCS ON DISTID, AS SOME SOURCE
#   DATA WILL BE MISSING (LEN(SOURCE) < LEN(CALCTABLE))


class additionalInvestments():
    
    def __init__(self, cvdf_object, sourcedf, concentrated_poverty=False):
        #getcontext().prec = 5
        self.cv = cvdf_object
        self.source = sourcedf
        self.tot_ase = pd.concat([self.source['enroll_all']['tot_ase'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.li_enroll = pd.concat([self.source['enroll_li']['dhs_final'], self.source['enroll_li'].loc[:,'distid':'distname']], axis=1)
        self.el_enroll = pd.concat([self.source['enroll_el']['el_final'], self.source['enroll_li'].loc[:,'distid':'distname']], axis=1)

        self.con_pov = concentrated_poverty
        
        #Define function for FTE calc
        # There is a difference in precision between Python and Excel that is,
        #   after much fiddling, insurmountable. We should include this caveat
        #   as a footnote in our documentation/app site.
        #   The absolute difference in the optimal method is 15,947, or
        #   0.00036% off the total cost sum
        
        # closest? abs diff from excel = 15,956
        # def FTEcalc(enroll_attrib, control_studtofte):
            
        #     result = pd.Series(np.floor(np.round((enroll_attrib.iloc[:,0] / control_studtofte), decimals=20)*100)/100)
        #     result = result.rename('count_FTE')
        #     result = pd.concat([result, enroll_attrib.iloc[:,1:]], axis=1)
        #     return result
        
        # fiddle with this : abs diff from excel = 15947
        def conpov_FTE_ratio(dhs_final, tot_ase, teach_type):
            """
            Identify schools in each poverty bin.

            Parameters
            ----------
            dhs_final : 
                DESCRIPTION.
            tot_ase : TYPE
                DESCRIPTION.
            teach_type: str
                can be "intervention", 'pupil_support', 'extended_day',
                or 'summer_school'

            Returns
            -------
            None.

            """
            
            proportion = pd.Series(dhs_final / tot_ase, name='prop_level_LI')
            # 0 = low income proportion less than 40%, keep orig LI element ratios
            # 1 = intervention teacher, pupil support teacher 1:115 ; ext_day
            #   and sum_sch teachers 1:110
            # 2 = intervention and pupil support 1:105 ; ext_day and sum_sch
            #   1:101
            less40_inter = self.cv.AIlowincome['intervention']
            less40_extday = self.cv.AIlowincome['ext_day']
            
            btw4065_inter = self.cv.AIlowincome['inter_pupsup_conpov_1']
            btw4065_extday = self.cv.AIlowincome['extday_sumsch_conpov_1']
            
            abv65_inter = self.cv.AIlowincome['inter_pupsup_conpov_2']
            abv65_extday = self.cv.AIlowincome['extday_sumsch_conpov_2']
            
            def pov_threshold_interpupsup(x):
                if x < 0.4:
                    x = less40_inter
                elif (x >= 0.4) & (x < 0.65):
                    x = btw4065_inter
                else:
                    x = abv65_inter
                return x
            
            def pov_threshold_extdaysumsch(x):
                if x < 0.4:
                    x = less40_extday
                elif (x >= 0.4) & (x < 0.65):
                    x = btw4065_extday
                else:
                    x = abv65_extday
                return x
            
            if (teach_type == 'intervention') | (teach_type == 'pupil_support'):
                pov_FTE = proportion.apply(pov_threshold_interpupsup)
            elif (teach_type == 'extended_day') | (teach_type == 'summer_school'):
                pov_FTE = proportion.apply(pov_threshold_extdaysumsch)

            
            return pov_FTE
        
        
        
        def FTEcalc(enroll_attrib, control_studtofte):
            
            result = pd.Series(np.floor(np.float32((enroll_attrib.iloc[:,0] / control_studtofte))*100)/100)
            result = result.rename('count_FTE')
            result = pd.concat([result, enroll_attrib.iloc[:,1:]], axis=1)
            return result
        
        
        def Costcalc(fteResult, salary):
            result = pd.Series(np.float32((fteResult.loc[:,'count_FTE'] * salary['sub_k_12'])*100/100))
            result = result.rename('cost_FTE')
            result = pd.concat([result, fteResult.iloc[:,1:]], axis=1)
            return result
        
        
        #no float modification : abs diff from excel = 19883
        # def Costcalc(fteResult, salary):
        #     result = np.floor((fteResult.loc[:,'count_FTE'] * salary['sub_k_12'])*100)/100
        #     result = result.rename('cost_FTE')
        #     result = pd.concat([result, fteResult.iloc[:,1:]], axis=1)
        #     return result
        
        if self.con_pov == True:
            # make FTE arrays
            print(self.con_pov)
            intpupFTE = conpov_FTE_ratio(self.li_enroll['dhs_final'], self.tot_ase['tot_ase'], 'intervention')
            extsumFTE = conpov_FTE_ratio(self.li_enroll['dhs_final'], self.tot_ase['tot_ase'], 'extended_day')
            
            # run FTE calcs with adjusted conpov ratios
            # Intervention Teacher
            self.INTERfte_li = FTEcalc(self.li_enroll, intpupFTE)
            # Pupil Support Staff
            self.PupSupfte_li = FTEcalc(self.li_enroll, intpupFTE)
            # Extended Day Teacher
            self.EXTfte_li = FTEcalc(self.li_enroll, extsumFTE)
            # Summer School Teacher
            self.SUMMERfte_li = FTEcalc(self.li_enroll, extsumFTE)
        else:
            print(self.con_pov)
            # Intervention Teacher FTE (Low Income)
            self.INTERfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['intervention'])
            # Pupil Support Staff FTE (Low Income)
            self.PupSupfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['pupil_support'])
            # Extended Day Teacher FTE (low income)
            self.EXTfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['ext_day'])
            # FTE Summer School Teacher (low income)
            self.SUMMERfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['summer_sch'])
            
            
            
            
        # Intervention Teacher Cost
        self.INTERcost_li = Costcalc(self.INTERfte_li, self.cv.CTavgsalary)
        
        # Pupil Support Staff Cost
        self.PupSupcost_li = Costcalc(self.PupSupfte_li, self.cv.CTavgsalary)
        
        # Extended Day Teacher Cost (low income)
        self.EXTcost_li = Costcalc(self.EXTfte_li, self.cv.CTavgsalary)
        
        # Summer School Teacher Cost (low income)
        self.SUMMERcost_li = Costcalc(self.SUMMERfte_li, self.cv.CTavgsalary)
        
        # Intervention Teacher FTE (english learner)
        self.INTERfte_el = FTEcalc(self.el_enroll, self.cv.AIenglearn['intervention'])
        # Intervention Teacher Cost (english learner)
        self.INTERcost_el = Costcalc(self.INTERfte_el, self.cv.CTavgsalary)
        
        # Pupil Support Staff FTE (english learner)
        self.PupSupfte_el = FTEcalc(self.el_enroll, self.cv.AIenglearn['pupil_support'])
        # Pupil Support Staff Cost (english learner)
        self.PupSupcost_el = Costcalc(self.PupSupfte_el, self.cv.CTavgsalary)
        
        # Extended Day Teacher FTE (english learner)
        self.EXTfte_el = FTEcalc(self.el_enroll, self.cv.AIenglearn['ext_day'])
        # Extended Day Teacher Cost (english learner)
        self.EXTcost_el = Costcalc(self.EXTfte_el, self.cv.CTavgsalary)
        
        # Summer School FTE (english learner)
        self.SUMMERfte_el = FTEcalc(self.el_enroll, self.cv.AIenglearn['summer_sch'])
        # Summer School Teacher cost (english learner)
        self.SUMMERcost_el = Costcalc(self.SUMMERfte_el, self.cv.CTavgsalary)
        
        # English Learner Core Teacher (english learner)
        self.CTfte_el = FTEcalc(self.el_enroll, self.cv.AIenglearn['el_core'])
        # English Learner Core Teacher Cost (english learner)
        self.CTcost_el = Costcalc(self.CTfte_el, self.cv.CTavgsalary)
        
        # Special Ed Teacher FTE
        self.SPedfte_sp = FTEcalc(self.tot_ase, self.cv.AIsped['sp_core'])
        # Special Ed Teacher Cost
        self.SPedcost_sp = Costcalc(self.SPedfte_sp, self.cv.CTavgsalary)
        
        # Instructional Assistant FTE (special ed)
        self.IAfte_sp = FTEcalc(self.tot_ase, self.cv.AIsped['instruct_assist'])
        # Instructional Assistant Cost (special ed)
        self.IAcost_sp = Costcalc(self.IAfte_sp, self.cv.IAassumedsalary)
        
        # School Psychologist FTE (special ed)
        self.Psychfte_sp = FTEcalc(self.tot_ase, self.cv.AIsped['sp_psych'])
        # School Psychologist Cost (special ed)
        self.Psychcost_sp = Costcalc(self.Psychfte_sp, self.cv.Psychavgsalary)
        
        # TOTAL COST
        self.tot_cost = pd.DataFrame(np.sum([self.Psychcost_sp.loc[:,'cost_FTE'],
                               self.IAcost_sp.loc[:,'cost_FTE'],
                               self.SPedcost_sp.loc[:,'cost_FTE'],
                               self.CTcost_el.loc[:,'cost_FTE'],
                               self.SUMMERcost_el.loc[:,'cost_FTE'],
                               self.EXTcost_el.loc[:,'cost_FTE'],
                               self.PupSupcost_el.loc[:,'cost_FTE'],
                               self.INTERcost_el.loc[:,'cost_FTE'],
                               self.SUMMERcost_li.loc[:,'cost_FTE'],
                               self.EXTcost_li.loc[:,'cost_FTE'],
                               self.PupSupcost_li.loc[:,'cost_FTE'],
                               self.INTERcost_li.loc[:,'cost_FTE']],
                               axis=0), columns=['tot_cost'])
        self.tot_cost = pd.concat([self.tot_cost, self.source['enroll_all'].loc[:,'distid':'distname']],axis=1)
        
        # FTE for Substitute Teacher Cost Determination "Teacher Salary"
        self.SubTCDfte = pd.DataFrame(np.sum([self.SPedfte_sp.loc[:,'count_FTE'],
                                  self.CTfte_el.loc[:,'count_FTE'],
                                  self.SUMMERfte_el.loc[:,'count_FTE'],
                                  self.EXTfte_el.loc[:,'count_FTE'],
                                  self.INTERfte_el.loc[:,'count_FTE'],
                                  self.SUMMERfte_li.loc[:,'count_FTE'],
                                  self.EXTfte_li.loc[:,'count_FTE'],
                                  self.INTERfte_li.loc[:,'count_FTE']], axis=0),
                                      columns=['SubTCDfte'])
        self.SubTCDfte = pd.concat([self.SubTCDfte, self.source['enroll_all'].loc[:,'distid':'distname']],axis=1)
        
        #TODO: do some testing to take a closer look at total costs
        # that are off by like 1.4k (e.g., Lyons, index 135)
        #CONCLUSION: FTE is off by .01 for pupil support (el) and intervention
        #   teacher, leading to about a total $1400 difference from tot_cost
        #   in orig calc. Not a calculation error.
        # self.attributes = vars(self)
        # self.probdict = {}
        # for key in self.attributes:
        #     if key in ('cv', 'source'):
        #         continue
        #     elif ('fte_' in key) | ('cost_' in key):
        #         self.probdict[key] = self.attributes[key].iloc[135,:]
        
        
        attributes = vars(self)
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                #if key in ['tot_cost','SubTCDfte']:
                df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            
                    
        self.df_full = df_full.copy()
        self.df_full = self.df_full.rename(columns={'tot_cost_tot_cost':'tot_cost',
                                                    'tot_ase_tot_ase':'tot_ase',
                                                    'SubTCDfte_SubTCDfte':'SubTCDfte'})
        

class perStudInvest():
    
    def __init__(self, cvdf_object, sourcedf, CItotsalcost_nosub, AItotcost, year):
        
        def PSIcostcalc(PKorK, cvCostType, colNamePrefix):
            grade = ['elem', 'mid', 'hs']
            if PKorK == 'pk':
                enrollList = ['pk_5', '6_8', '9_12']
                enroll = [self.pk_5_enroll, self.mid_6_8_enroll, self.hs_9_12_enroll]
            elif PKorK == 'k':
                enrollList = ['k_5', '6_8', '9_12']
                enroll = [self.k_5_enroll, self.mid_6_8_enroll, self.hs_9_12_enroll]
            
            tempdict = {}
            for idx,item in enumerate(enrollList):
                tempdict[item] = pd.Series(enroll[idx].loc[:,f'enroll_school_{grade[idx]}_{enrollList[idx]}'] *
                                        cvCostType[grade[idx]],
                                        name=f'{colNamePrefix}_{enrollList[idx]}_cost')
            
            total = pd.Series(np.sum([tempdict[f'{PKorK}_5'],
                                      tempdict['6_8'],
                                      tempdict['9_12']],axis=0),
                              name=f'tot_cost_{colNamePrefix}')
            
            allCosts = pd.concat([tempdict[f'{PKorK}_5'],
                                  tempdict['6_8'],
                                  tempdict['9_12'],
                                  total,
                                  enroll[0].iloc[:,1:]],axis=1)
            
            return allCosts
        
        
        # import from other objects
        self.cv = cvdf_object
        self.source = sourcedf
        
        # some years have this adequacy column that affects compTech costs
        #TODO: UPDATE THIS TO REFLECT TECH FUNDING BONUS IN ALL YEARS BUT 2018
        if year != 2018:
            self.techFundBonus = self.source['PSI_techFundBonus']
        
        self.tot_sal_cost_nosub = CItotsalcost_nosub
        self.tot_sp_pop_salary_cost = AItotcost
        self.tot_sp_pop_salary_cost = self.tot_sp_pop_salary_cost.rename("total_special_pop_salary_cost")
        self.tot_ase = pd.concat([self.source['enroll_all']['tot_ase'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.pk_5_enroll = pd.concat([self.source['enroll_all']['enroll_school_elem_pk_5'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.k_5_enroll = pd.concat([self.source['enroll_all']['enroll_school_elem_k_5'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.mid_6_8_enroll = pd.concat([self.source['enroll_all']['enroll_school_mid_6_8'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.hs_9_12_enroll = pd.concat([self.source['enroll_all']['enroll_school_hs_9_12'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        
        # Gifted costs
        self.gifted = PSIcostcalc('k', self.cv.PSIgifted, 'gifted')
        
        # Professional Development costs
        self.profdev = PSIcostcalc('pk', self.cv.PSIprofdev, 'profdev')
        
        # Instruction materials costs
        self.instructmats = PSIcostcalc('pk', self.cv.PSIim, 'instruct_materials')
        
        # Assessments costs
        self.assessments = PSIcostcalc('pk', self.cv.PSIassess, 'assessments')
        
        # Tech and Computer costs
        #TODO: SEE HOW THESE DIFFER BETWEEN YEARS; 2018 != 2023
        # will need to read in data column with 1s and 0s from calc workbook
        def tech(year):
            grade = ['elem', 'mid', 'hs']
            enrollList = ['pk_5', '6_8', '9_12']
            enroll = [self.pk_5_enroll, self.mid_6_8_enroll, self.hs_9_12_enroll]
            
            if year != 2018:
                # get indices of 1s and 0s
                index1 = [index for index,value in enumerate(self.techFundBonus.iloc[:,1]) if value == 1]
                index0 = [index for index,value in enumerate(self.techFundBonus.iloc[:,1]) if value == 0]
                
                tempdict = {}
                for idx, elem in enumerate(enrollList):
                    # subset enrollment data by above indices
                    enroll1 = enroll[idx].loc[index1]
                    enroll0 = enroll[idx].loc[index0]
                    
                    # math where adequeacy < 90% = 1
                    temp1 = pd.Series(np.floor(((enroll1.iloc[:,0] * self.cv.PSItech[f'{grade[idx]}']) *
                                                2) * 100) / 100, name=f'tech_{elem}_cost')
                    # put it back together with identifiers
                    temp1 = pd.concat([temp1, enroll1.iloc[:,1:]], axis=1)
                    
                    # math where adequacy < 90 = 0
                    temp0 = pd.Series(np.floor((enroll0.iloc[:,0] * self.cv.PSItech[f'{grade[idx]}']) *
                                               100) / 100, name=f'tech_{elem}_cost')
                    # put it back together with identifiers
                    temp0 = pd.concat([temp0, enroll0.iloc[:,1:]], axis=1)
                    
                    # stack and sort temp1 and temp0, put it in a dict
                    tempdict[f'{elem}'] = (pd.concat([temp1,temp0])).sort_values(by="distid")
                    
                total = pd.Series(np.sum([tempdict['pk_5'].loc[:,'tech_pk_5_cost'],
                                          tempdict['6_8'].loc[:,'tech_6_8_cost'],
                                          tempdict['9_12'].loc[:,'tech_9_12_cost']],axis=0),
                                  name='tot_cost_compTech')
                
                allCosts = pd.concat([tempdict['pk_5'].loc[:,'tech_pk_5_cost'],
                                      tempdict['6_8'].loc[:,'tech_6_8_cost'],
                                      tempdict['9_12'].loc[:,'tech_9_12_cost'],
                                      total,
                                      enroll[0].iloc[:,1:]],axis=1)
            elif year == 2018:
                tempdict = {}
                for idx,elem in enumerate(enrollList):
                    temp = pd.Series(np.floor((enroll[idx].loc[:,f'enroll_school_{grade[idx]}_{elem}'] * self.cv.PSItech[f'{grade[idx]}']) *
                                           100) / 100, name=f'tech_{elem}_cost')
                    tempdict[f'{elem}'] = pd.concat([enroll[idx].iloc[:,1:], temp])
                
                total = pd.Series(np.sum([tempdict['pk_5'].loc[:,'tech_pk_5_cost'],
                                          tempdict['6_8'].loc[:,'tech_6_8_cost'],
                                          tempdict['9_12'].loc[:,'tech_9_12_cost']],axis=0),
                                  name='tot_cost_compTech')
                allCosts = pd.concat([tempdict['pk_5'].loc[:,'tech_pk_5_cost'],
                                      tempdict['6_8'].loc[:,'tech_6_8_cost'],
                                      tempdict['9_12'].loc[:,'tech_9_12_cost'],
                                      total,
                                      enroll[0].iloc[:,1:]],axis=1)
                
                
            return allCosts
        
        self.tech = tech(year)
                    
        # #self.tech = PSIcostcalc('pk', self.cv.PSItech, 'compTech')
        
        # Activities costs
        self.activities = PSIcostcalc('k', self.cv.PSIactiv, 'activities')
        
        # Maintenance and Ops costs
        self.maintops = PSIcostcalc('pk', self.cv.PSICentMO, 'maint_ops')
        
        # Central Office costs
        self.centoffice = PSIcostcalc('pk', self.cv.PSICentCO, 'central_office')
        
        # Employee Benefits
        # TODO: NEED TO CONCAT THESE WITH INFO
        self.core_ben_k_12 = pd.Series(np.sum([self.tot_sal_cost_nosub, self.tot_sp_pop_salary_cost],axis=0) *
                                                self.cv.PSICentEB['elem'], name='employee_core_benefit')
        
        self.centoff_ben_pk_12 = pd.Series((np.sum([self.pk_5_enroll.iloc[:,0],
                                                    self.mid_6_8_enroll.iloc[:,0],
                                                    self.hs_9_12_enroll.iloc[:,0]],axis=0)*
                                            self.cv.PSICentEBC['elem'])*
                                            self.cv.PSICentEB['elem'], name='employee_central_office_benefit')
        
        self.mo_ben_pk_12 = pd.Series((np.sum([self.pk_5_enroll.iloc[:,0],
                                              self.mid_6_8_enroll.iloc[:,0],
                                              self.hs_9_12_enroll.iloc[:,0]],axis=0)*
                                        self.cv.PSICentEBMO['elem'])*
                                      self.cv.PSICentEB['elem'], name='employee_maint_ops_benefit')
        
        self.tot_emp_ben = pd.Series(np.sum([self.core_ben_k_12,
                                              self.centoff_ben_pk_12,
                                              self.mo_ben_pk_12],axis=0),
                                      name='total_employee_benefits')
        
        self.employeeBenefit = pd.concat([self.core_ben_k_12,
                                          self.centoff_ben_pk_12,
                                          self.mo_ben_pk_12,
                                          self.tot_emp_ben,
                                          self.k_5_enroll.iloc[:,1:]],
                                          axis=1)
        
        # Total Costs
        self.tot_cost = pd.Series(np.sum([self.tot_emp_ben,
                                          self.centoffice.loc[:,'tot_cost_central_office'],
                                          self.maintops.loc[:,'tot_cost_maint_ops'],
                                          self.activities.loc[:,'tot_cost_activities'],
                                          self.tech.loc[:,'tot_cost_compTech'],
                                          self.assessments.loc[:,'tot_cost_assessments'],
                                          self.instructmats.loc[:,'tot_cost_instruct_materials'],
                                          self.profdev.loc[:,'tot_cost_profdev'],
                                          self.gifted.loc[:,'tot_cost_gifted']],axis=0),
                                  name='tot_cost')

        self.tot_cost_cwi = pd.Series(np.floor(((self.tot_ase.iloc[:,0] * self.cv.PSICentEBC['elem']) +
                                                (self.tot_ase.iloc[:,0] * self.cv.PSICentEBMO['elem'])) *100) / 100,
                                      name='tot_cost_subject_cwi')
        
        self.tot_cost_nocwi = pd.Series(self.tot_cost-self.tot_cost_cwi,
                                        name='tot_cost_not_subject_cwi')
        
        # self.totalCosts = pd.concat([self.tot_cost,
        #                               self.tot_cost_cwi,
        #                               self.tot_cost_nocwi,
        #                               self.pk_5_enroll.iloc[:,1:]],
        #                             axis=1)
        
        attributes = vars(self)
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                #assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                #if key in ['tot_cost','SubTCDfte']:
                #df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    #assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == pd.core.frame.Series:
                df_full = pd.merge(df_full, to_add, left_index=True, right_index=True, how='left')
            
                    
        self.df_full = df_full.copy()
        

class baseCalc1():
    
    def __init__(self, cvdf_object, sourcedata, CItot, AItot, PSItotcwi, PSItotnocwi):
        
        self.cv = cvdf_object
        self.source = sourcedata
        self.CItot = CItot
        self.CItot = self.CItot.rename('tot_CI_cost')
        self.AItot = AItot
        self.AItot = self.AItot.rename('tot_AI_cost')
        self.PSItot_cwi = PSItotcwi
        self.PSItot_nocwi = PSItotnocwi
        self.enrollment = pd.concat([self.source['enroll_all'].loc[:,'tot_ase'],
                                     self.source['enroll_all'].loc[:,'distid':'orgtype']],
                                     axis=1)
        
        # Adequacy Target
        self.ad_target = pd.Series(np.sum([self.CItot,
                                           self.AItot,
                                           self.PSItot_cwi,
                                           self.PSItot_nocwi],
                                          axis=0),
                                   name='adequacy_target')
        
        # Regionalization Factor
        self.reg_factor = self.source['region_factor'].loc[:,'region_factor_ebm']
        
        # Final Adequacy Target (adjusted for regionalization)
        self.final_ad_target = pd.Series(np.floor((((self.CItot + self.PSItot_cwi + self.AItot) *
                                                    self.reg_factor) + self.PSItot_nocwi) *100) / 100,
                                         name='final_adequacy_target')
        
        # Final Adequacy Target Per Student (adjusted for regionalization)
        self.final_ad_targ_perstud = pd.Series(np.floor((self.final_ad_target /
                                                         self.enrollment.loc[:,'tot_ase']) *
                                                        100) / 100, name="final_adequacy_targ_per_student")
        
        # self.allAdequacy = pd.concat([self.ad_target,
        #                               self.reg_factor,
        #                               self.final_ad_target,
        #                               self.final_ad_targ_perstud,
        #                               self.enrollment.iloc[:,1:]],
        #                              axis=1)
        
        attributes = vars(self)
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source','enrollment']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source','enrollment']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                #assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                #if key in ['tot_cost','SubTCDfte']:
                #df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    #assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == pd.core.frame.Series:
                df_full = pd.merge(df_full, to_add, left_index=True, right_index=True, how='left')
            
                    
        self.df_full = df_full.copy()

class LCT():
    
    def __init__(self, cvdf_object, sourcedata, BCfin_adj_target, BCfin_adj_targ_perstud, fiscalYear):
        
        self.cv = cvdf_object
        self.source = sourcedata
        self.enrollment = pd.concat([self.source['enroll_all'].loc[:,'tot_ase'],
                                     self.source['enroll_all'].loc[:,'distid':'orgtype']],
                                     axis=1)
        self.adj_eav = self.source['adjusted_eav'].loc[:,'distid':'step3_adjusted_forebf']
        self.final_ad_targ = BCfin_adj_target
        self.final_ad_targ_perstud = BCfin_adj_targ_perstud
        chi_idx = list(np.where(self.enrollment['distid'] == '1501629902500'))
        chi_idx = chi_idx[0]
        
        
        #Local Capacity Ratio (LCR)
        # need to merge adj_eav with enrollment by distid to get nulls in adj_eav
        self.adj_eav = self.enrollment.merge(right=self.adj_eav, how='left', on='distid')

            
            
            
        self.LCR = pd.Series(np.floor((self.adj_eav.loc[:,'step3_adjusted_forebf'] / self.final_ad_targ)*100)/100,
                             name='local_capacity_ratio')
        
        #Adjusted LCR
        def adjLCR(orgtype, lcr):
            lcr_list = []
            for idx,elem in enumerate(orgtype):
                if elem == 'Unit':
                    # might need to do .iloc for this
                    x = round(lcr[idx], 2)
                elif elem == 'Elementary':
                    x = round(lcr[idx] * (9/13), 2)
                elif elem == 'High School':
                    x = round(lcr[idx] * (4/13), 2)
                else:
                    x = 0
                lcr_list.append(x)
            return pd.Series(lcr_list, name='adjLCR')
        
        self.adj_LCR = pd.Series(adjLCR(self.enrollment.loc[:,'orgtype'], self.LCR),
                                 name='adjusted_LCR')
        
        # Weighted LCR value
        self.weighted_LCR = pd.Series(np.floor((self.adj_LCR * self.enrollment.loc[:,'tot_ase'])*100)/100,
                                      name='weighted_LCR')
        
        # Total State Enrollment
        self.tot_enroll = sum(self.enrollment.loc[:,'tot_ase'])
        
        # Weighted Average
        self.weighted_avg = np.floor((sum(self.weighted_LCR.fillna(0)) / self.tot_enroll)*100)/100
        
        # Variance
        def variance(weighted_lcr, adjusted_lcr, weighted_avg):
            variance = []
            for idx,elem in enumerate(weighted_lcr):
                if elem > 0:
                    variance.append(np.floor(((adjusted_lcr[idx] - weighted_avg)**2)*100)/100)
                else:
                    variance.append(0)
            return pd.Series(variance, name='variance')
        
        self.variance = pd.Series(variance(self.weighted_LCR, self.adj_LCR, self.weighted_avg),
                                  name='variance')
        
        # Weighted Variance
        self.weighted_var = pd.Series(np.floor((self.variance * self.enrollment.loc[:,'tot_ase'])*100)/100,
                                      name='weighted_variance')
        
        # Total Weighted Variance
        self.tot_weight_var = sum(self.weighted_var)
        
        # Weighted Standard Deviation
        self.weighted_stdev = np.floor((math.sqrt(self.tot_weight_var / self.tot_enroll))*100)/100
        
        # Cumulative Distribution Resulting in a Percentile Rank of LCR
        self.cumulative_dist = pd.Series(np.floor(norm.cdf(x=self.adj_LCR, loc=self.weighted_avg, scale=self.weighted_stdev)*10000)/10000,
                                         name='cumulative_dist_rank')
        
        # Local Capacity Percentage (LCP) capped at 90%
        def lcp(x):
            if x >= .90:
                x = .90
            elif (x >= .05) & (x < .9):
                x = x
            else:
                x = .10
            return x
        
        self.lcp = pd.Series(self.cumulative_dist.apply(lcp), name='local_capacity_percentage')
        
        # Local Capacity Target
        self.lct = pd.Series(np.floor((self.final_ad_targ * self.lcp)*100)/100,
                             name='local_capacity_target')
        
        # CPPRT
        # gotta rip this directly
        self.cpprt = self.source['LCT'].loc[:,'CPPRT']
        
        # Base Funding Minimum (Gross previous year distributions)
        prevyear = str(fiscalYear-1)
        string = f'total_bfm_fy{prevyear}'
        self.bfm = self.source['bfm_prevYear'].loc[:,string]
        
        # TODO: Preliminary Resources
        # this one is going to be a problem for years with mis-matched schools
        # 2018, 2019, maybe 2020?
        self.prelim_res = pd.Series([0 if elem == 0 else self.lct.loc[idx] + self.bfm.loc[idx] + self.cpprt.loc[idx] for idx, elem in enumerate(self.enrollment.loc[:,'tot_ase'])],
                                    name='preliminary_resources')
        
        # Preliminary % of Adequacy
        
        def prelimPercAd(prelimRes, finaladtarget):
            temp = []
            for idx, elem in enumerate(prelimRes):
                finadtarg = finaladtarget.loc[idx]
                if finadtarg != 0:
                    op = elem / finadtarg
                    if op < 1:
                        #print(f'op is less than 1: {op}')
                        temp.append(op)
                        #print(f'temp value: {temp[idx]}')
                    else:
                        #print(f'op is greater than 1: {op}')
                        temp.append(1)
                        #print(f'temp value: {temp[idx]}')
                elif finadtarg == 0:
                    #print('divide by zero error')
                    temp.append(0)
            return pd.Series(temp, name='preliminary_percent_adequacy')
        
        self.prelim_per_ad = pd.Series(prelimPercAd(self.prelim_res, self.final_ad_targ),
                                       name='prelim_perc_adequacy')
        
        # Adjusted EAV for real receipts calculation
        self.adj_eav_rrc = self.enrollment.merge(right=self.adj_eav, how='left', on='distid')
        self.adj_eav_rrc = self.adj_eav_rrc.loc[:,'step1_adjusted']
        #TODO: convert nans to zeros
        
        # Adjusted OTR ; need to merge with enrollment first to get matching lengths
        self.adj_otr = self.source['adjusted_otr']
        self.adj_otr = self.enrollment.merge(right=self.adj_otr, how='left', on='distid')
        self.adj_otr = self.adj_otr.loc[:,'otr_final']
        #TODO: convert nans to zeros
        
        # Calculated Local Revenue (real receipts)
        self.clr = pd.Series(np.floor((self.adj_eav_rrc * self.adj_otr)*100)/100,
                             name='calc_loc_revenue')
        
        # Calculated Real Receipts adjustments
        self.crr_adj = pd.Series([0 if elem < self.lct.loc[idx] else np.floor((elem - self.lct.loc[idx]) * self.lcp.loc[idx]) for idx, elem in enumerate(self.clr)],
                                 name='calc_real_receipts_adj')
        
        # Final adjusted LCT
        def roundme(x):
            x = round(x, 2)
            return x
        
        #will need to write in handler for Chicago's pension issue
        #TODO: identify where to get pension value, include this in inputs
        def finLCT(clr, lct, crr_adj):
            temp = []
            for idx, elem in enumerate(clr):
                compare = lct.loc[idx]
                if elem > compare:
                    temp.append(compare+crr_adj.loc[idx])
                else:
                    temp.append(compare)
            temp = pd.Series(temp, name='fin_adj_LCT').apply(roundme)
            return pd.Series(temp)
        
        self.fin_adj_lct = finLCT(self.clr, self.lct, self.crr_adj)
        
        # FY 17 SGSA
        # get rid of the totals row with the :-1
        self.sgsa = self.source['LCT'].loc[:,'FY17SGSA']
        
        # Adjusted Base Funding Minimum
        self.adj_base_fund_min = pd.Series([0 if self.enrollment.loc[idx,'tot_ase'] == 0 else round((self.bfm.loc[idx] - elem) + (elem * self.prelim_per_ad.loc[idx]), 2) for idx, elem in enumerate(self.sgsa)],
                                           name='adj_bfm')
        
        # Final Resources
        self.fin_res = pd.Series(round(self.cpprt + self.fin_adj_lct + self.adj_base_fund_min, 2),
                                 name='final_resources')
        
        # adjust Final Resources for CHI to account for teacher pension
        self.fin_res[chi_idx] = self.fin_res[chi_idx] - self.source['chi_pension'].iloc[0,1]
        
        # Final Adequacy Target
        self.fin_perc_ad = pd.Series(self.fin_res / self.final_ad_targ,
                                     name='final_perc_adequacy')
        
        attributes = vars(self)
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source','adj_eav']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source','adj_eav','enrollment']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                #assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                #if key in ['tot_cost','SubTCDfte']:
                #df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    #assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == pd.core.frame.Series:
                df_full = pd.merge(df_full, to_add, left_index=True, right_index=True, how='left')
            
                    
        self.df_full = df_full.copy()
        
class baseCalc2():
    
    def __init__(self, sourcedf, tierdf, LCT,
                 BC1, tot_ebf_funding, prop_tax_rel_amt, year, test_TDR=False, conpov=False):
        
        self.source = sourcedf
        self.tierdf = tierdf
        self.ebf_funding = tot_ebf_funding - prop_tax_rel_amt
        self.t1_alloc_rate = 0.3
        self.bfm = LCT.adj_base_fund_min
        self.bfm_gross = LCT.bfm
        self.bc1 = BC1
        self.fin_adj_lct = LCT.fin_adj_lct
        self.fin_res = LCT.fin_res
        self.fin_perc_ad = LCT.fin_perc_ad
        self.fin_adj_ad_targ = BC1.final_ad_target
        self.enrollment = pd.concat([self.source['enroll_all'].loc[:,'tot_ase'],
                                     self.source['enroll_all'].loc[:,'distid':'orgtype']],
                                     axis=1)
        self.conpov = conpov
        self.t1test = test_TDR
        self.lcp = LCT.lcp
        
        # Adequacy Funding Gap
        self.ad_fund_gap = pd.Series(self.fin_adj_ad_targ - self.fin_res,
                                     name='adequacy_fund_gap')
        
        # Final Adequacy Level
        self.fin_ad_lv = pd.Series(self.fin_res / self.fin_adj_ad_targ,
                                   name='fin_adequacy_lvl')
        
            
        # Fat = 'OrigFinalAdequacyTargetAdjustedForRegionalizationFactor'
        # Fal = 'OrigFinalAdequacyLevel'
        # Fir = 'OrigFinalResources'
        # Lcp = 'OrigLocalCapacityPercentageCappedAt90Per'
    
        self.T1FG = (self.ebf_funding * 0.5) / self.t1_alloc_rate    

        def Gap(y):
            T1cutoff = np.where(self.fin_ad_lv < y, (y * self.fin_adj_ad_targ.astype(float).round(2)) - self.fin_res.astype(float).round(2), 0)
            return sum(T1cutoff)
        
        # Define the 'targetratio' function
        
        def TargetRatio(x):
            return np.abs(Gap(x) - self.T1FG)
        
        
        self.optimalCutOff = minimize_scalar(TargetRatio, bounds=(0, 1), tol=0)     
   
        
        # Tier Assignment
        # TODO: change this around once we've fixed the tier1 allocation
        #   modeling issue, so that conpov and target ratios can play nice
        #   together
        def tier_ass(fin_ad_level):#, conpov=False): #targ_ratio, tier1test=False):
            #print(conpov)
            temp = []
            for idx,elem in enumerate(fin_ad_level):
                if elem == 0:
                    temp.append(0)
                elif elem < self.optimalCutOff.x:
                    temp.append(1)
               # elif (conpov==True) & (elem < self.optimalCutOff.x):# & (tier1test==False):
                    #print('conpov assignment is on')
                    #temp.append(1)
                #elif (conpov==False) & (tier1test==True) & (elem < self.optimalCutOff.x):
                   # temp.append(1)
                #elif (elem < targ_ratio.loc[:,'Tier1'][0]) & (conpov==False) & (tier1test==False):
                 #   temp.append(1)
                elif elem < .9:
                    temp.append(2)
                elif (elem >= .9) & (elem < 1):
                    temp.append(3)
                elif elem > 1:
                    temp.append(4)
            return pd.Series(temp, name='tier')
        
        # if (self.conpov==False):# & (self.t1test ==False):
        #     self.tier = tier_ass(self.fin_ad_lv)#, self.tierdf['targetRatios'])
        # #elif (self.t1test==True) & (self.conpov==False):
        #     #self.tier = tier_ass(self.fin_ad_lv, self.tierdf['targetRatios'], tier1test=True)
        # elif (self.conpov==True):# & (self.t1test==False):
        #     self.tier = tier_ass(self.fin_ad_lv, conpov=True) #self.tierdf['targetRatios'], 
        # #else:
        #     #raise "Code not set up for conpov=True & t1test=True"
        
        self.tier = tier_ass(self.fin_ad_lv)
        
        # Flag Tier 1
        def tier1flag(x):
            if x == 1:
                x = 1
            else:
                x = 0
            return x
        
        self.flagtier1 = pd.Series(self.tier.apply(tier1flag),
                                   name='flag_tier1')
        
        # Tier 1 Funding Gap
        self.t1_fund_gap = pd.Series([0 if elem == 0 else (self.optimalCutOff.x * self.fin_adj_ad_targ[idx]) - self.fin_res[idx] for idx,elem in enumerate(self.flagtier1)],
                                     name='tier1_fund_gap')
        
        # Tier 1 Funding
        self.t1_funding = pd.Series([0 if elem == 0 else self.t1_fund_gap[idx] * self.tierdf['fundAllocRate'].loc[:,'Tier1'][0] for idx, elem in enumerate(self.flagtier1)],
                                    name='tier1_funding')
        
        # Tier 2 Funding Gap
        def t2fundgap(t2targratio, tier1fund, tierass, finadtargadj, finres, lcp):
            temp = []
            for idx,elem in enumerate(tierass):
                if (elem == 2) | (elem == 1):
                    temp.append(((t2targratio * finadtargadj[idx]) - finres[idx] - tier1fund[idx]) * (1-lcp[idx]))
                else:
                    temp.append(0)
            return pd.Series(temp, name='tier2_fund_gap')
        
        self.t2_fund_gap = t2fundgap(self.tierdf['targetRatios'].loc[:,'Tier2'][0],
                                      self.t1_funding,
                                      self.tier,
                                      self.fin_adj_ad_targ,
                                      self.fin_res,
                                      self.lcp)
        
        # calculate T2 allocation rate
        self.T2FGsum = sum(self.t2_fund_gap)
        self.T2AR = (0.49 * self.ebf_funding) / self.T2FGsum
        if self.T2AR >= 1:
            self.T2AR = 1
        
        
        # Tier 2 Funding Step 1
        self.tier2funds1 = pd.Series(self.t2_fund_gap * self.T2AR,
                                     name='tier2_fund_step1')
            
        # Original Tier 2 fundingper student
        self.orig_t2_fund_perstud = pd.Series(self.tier2funds1 / self.enrollment.loc[:,'tot_ase'],
                                              name='orig_tier2_fund_perstud')
        
        # Tier 2 Funding step 2
        def t2fs2(t2_fund_s1, tierass, t3maxtfundpstud, orig_t2_pstud, totase):
            temp = []
            for idx, elem in enumerate(tierass):
                if (elem == 2) & (orig_t2_pstud[idx] < t3maxtfundpstud):
                    temp.append(t3maxtfundpstud * totase[idx])
                else:
                    temp.append(t2_fund_s1[idx])
            return pd.Series(temp, name='t2_fund_step2')
                
        self.tier2funds2 = t2fs2(self.tier2funds1,
                                  self.tier,
                                  self.tierdf['maxTierFundPerStud'].loc[:,'Tier3'][0],
                                  self.orig_t2_fund_perstud,
                                  self.enrollment.loc[:,'tot_ase'])
        
        # Tier 2 Step 1 Orig / Revised Step 2 Funding %
        self.fundPerc = sum(self.tier2funds1) / sum(self.tier2funds2)
        
        # Tier 2 funding step 3
        self.t2funds3 = pd.Series(self.tier2funds2 * self.fundPerc,
                                  name='tier2_fund_step3')
        
        # Tier 1 funding per student
        self.t1_fund_perstud = pd.Series([0 if elem == 0 else elem / self.enrollment.loc[idx,'tot_ase'] for idx, elem in enumerate(self.t1_funding)],
                                          name='tier1_funding_perstud')
        
        # Final Tier 2 per student
        self.fin_t2_fund_perstud = pd.Series(self.t2funds3 / self.enrollment.loc[:,'tot_ase'],
                                             name='final_tier2_funding_perstudent')
        
        # calculate t3 allocation rate
        self.T3adsum = sum(np.array(np.where(self.tier == 3, self.fin_adj_ad_targ, 0)))
        self.T3AR = (self.ebf_funding * 0.009) / self.T3adsum
        
        
        # Tier 3 Funding
        self.t3_funding = pd.Series([0 if elem != 3 else self.fin_adj_ad_targ[idx] * self.T3AR for idx,elem in enumerate(self.tier)],
                                    name='tier3_funding')
        
        
        
        # Tier 3 Per Student
        self.t3_fund_perstud = pd.Series(self.t3_funding / self.enrollment.loc[:,'tot_ase'],
                                         name='tier3_fund_perstudent')
        
        # calculate tier 4 allocation rate
        self.T4adsum = sum(np.array(np.where(self.tier == 4, self.fin_adj_ad_targ, 0)))
        self.T4AR = (self.ebf_funding * 0.001) / self.T4adsum
        
        
        # Tier 4 Funding
        self.t4_funding = pd.Series([0 if elem != 4 else self.fin_adj_ad_targ[idx] * self.T4AR for idx,elem in enumerate(self.tier)],
                                    name='tier4_funding')
        
        # Tier 4 Funding Per Student
        self.t4_fund_perstud = pd.Series(self.t4_funding / self.enrollment.loc[:,'tot_ase'],
                                         name='tier4_fund_perstudent')
        
        # Calculated New FY Funding (tier funding)
        self.tot_tier_funding = pd.Series(np.floor((self.t4_funding + self.t3_funding + self.t2funds3 + self.t1_funding) * 100) / 100,
                                          name='tot_tier_funding')
        
        # FY Tier Funding Per Pupil
        self.tot_tier_fund_perstud = pd.Series(np.floor((self.tot_tier_funding / self.enrollment.loc[:,'tot_ase']) * 100) / 100,
                                               name='tot_tier_fund_perstudent')
        
        # Total Gross FY State Contribution
        self.tot_gross_state_contrib = pd.Series(self.tot_tier_funding + self.bfm_gross,
                                                 name='tot_gross_state_contribution')
        
        # TODO: EBF adjustments -- CHECK EVERY YEARS FOR THIS
        
        blank_ebf_adjus_years = [2023, 2024]
        if year in blank_ebf_adjus_years:
            self.ebf_adjust = pd.Series([0] * len(self.flagtier1),
                                        name='ebf_adjustments')
        
        # Total NET FY state contribution
        self.tot_net_state_contrib = pd.Series(self.ebf_adjust + self.tot_gross_state_contrib,
                                               name='total_net_state_contribution')
        
        attributes = vars(self)
        df_keys = list(attributes.keys())
        while df_keys[0] in ['cv','source','enrollment','tierdf']:
            df_keys.pop(0)
        while attributes[df_keys[0]].__class__ != pd.core.frame.DataFrame:
            df_keys.append(df_keys.pop(0))
        # concat all DFs; start from first one instead of empty
        #print(f'key 0: {df_keys[0]}')
        df_full = attributes[df_keys[0]].copy()
        
        # rename cols from initial DF 
        oldnames = [i for i in df_full.columns if i not in ['distid','distname']]
        df_full = df_full.rename(columns={oldname: f'{df_keys[0]}_{oldname}' for oldname in oldnames})
        for key in df_keys[1:]:
            if key in ['cv','source','enrollment','tierdf']:
                continue
            to_add = attributes[key]
            if to_add.__class__ == pd.core.frame.DataFrame:
                to_merge = [i for i in to_add.columns if i not in ['distid','distname']]
                #assert(len(to_merge) == 1) # should only be one column to merge
                df_full = pd.merge(df_full, to_add[['distid'] + to_merge],on='distid', how='left')
                #if key in ['tot_cost','SubTCDfte']:
                #df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == dict:
                for key2,df2 in to_add.items():
                    to_merge = [i for i in df2.columns if i not in ['distid','distname']]
                    #assert(len(to_merge) == 1) # should only be one column to merge
                    df_full = pd.merge(df_full, df2[['distid'] + to_merge],on='distid', how='left')
                    df_full = df_full.rename(columns={oldname: f'{key}_{oldname}' for oldname in to_merge})
            elif to_add.__class__ == pd.core.frame.Series:
                df_full = pd.merge(df_full, to_add, left_index=True, right_index=True, how='left')
            
                    
        self.df_full = df_full.copy()
        
        
def combine(BC1base, BC1alter, BC2base, BC2alter, CIbase, CIalter, PSIbase,
            PSIalter, AIbase, AIalter, LCTbase, LCTalter):
    
    #make two whole datasets, one base, one altered, then concat descriptors
    alter = [BC1alter.df_full, BC2alter.df_full, CIalter.df_full,
             PSIalter.df_full, AIalter.df_full, LCTalter.df_full]
    base = [BC1base.df_full, BC2base.df_full, CIbase.df_full,
            PSIbase.df_full, AIbase.df_full, LCTbase.df_full]
    

    for idx,elem in enumerate(alter):
        columns = alter[idx].columns
        if 'enrollment_tot_ase' in columns:
            alter[idx] = alter[idx].drop(['enrollment_tot_ase'], axis=1)
        if 'distname' in columns:
            alter[idx] = alter[idx].drop(['distname'], axis=1)

    for idx,elem in enumerate(base):
        columns = base[idx].columns
        if 'enrollment_tot_ase' in columns:
            base[idx] = base[idx].drop(columns=['enrollment_tot_ase'])
        if 'distname' in columns:
            base[idx] = base[idx].drop(columns='distname')
    
    all_BC1 = pd.merge(BC1alter.df_full, BC1base.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    all_BC2 = pd.merge(BC2alter.df_full, BC2base.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    all_CI = pd.merge(CIalter.df_full, CIbase.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    all_PSI = pd.merge(PSIalter.df_full, PSIbase.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    all_AI = pd.merge(AIalter.df_full, AIbase.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    all_LCT = pd.merge(LCTalter.df_full, LCTbase.df_full, on='distid',how='left',
                       suffixes=['_altered','_original'])
    
    
    return [all_BC1, all_BC2, all_CI, all_PSI, all_AI, all_LCT]

            
     
# tot_tier_funding, region, flag_CP, distid, distname, final_adequacy_target from BC2_base
# want to create a figure of all four regions, percent pos/neg change by district
 # stem plot       
        
        
        
        
cv_base = controlvar(cvdfdict_all['FY2024_CV'])

AI_base = additionalInvestments(cv_base, sourcedf_all['FY2024_source'], concentrated_poverty=False)
CI_base = coreInvestments(cv_base, sourcedf_all['FY2024_source'], AI_base.SubTCDfte.loc[:,'SubTCDfte'], AI_base.IAfte_sp.loc[:,'count_FTE'])
PSI_base = perStudInvest(cv_base, sourcedf_all['FY2024_source'], CI_base.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI_base.tot_cost.loc[:,'tot_cost'], 2024)
BC1_base = baseCalc1(cv_base, sourcedf_all['FY2024_source'],CI_base.tot_cost.loc[:,'total_cost'], AI_base.tot_cost.loc[:,'tot_cost'],PSI_base.tot_cost_cwi, PSI_base.tot_cost_nocwi)
LCT_base = LCT(cvdfdict_all['FY2024_CV'], sourcedf_all['FY2024_source'], BC1_base.final_ad_target, BC1_base.final_ad_targ_perstud, 2024)
BC2_base = baseCalc2(sourcedf_all['FY2024_source'], tierdict_all['FY2024_tier'], LCT=LCT_base, BC1=BC1_base, tot_ebf_funding=350_000_000, prop_tax_rel_amt=50_000_000, test_TDR=True, conpov=False, year=2024)
        
        

# AI_conpov = additionalInvestments(cv_base, sourcedf_all['FY2023_source'], concentrated_poverty=True)
# CI_conpov = coreInvestments(cv_base, sourcedf_all['FY2023_source'], AI_conpov.SubTCDfte.loc[:,'SubTCDfte'], AI_conpov.IAfte_sp.loc[:,'count_FTE'])
# PSI_conpov = perStudInvest(cv_base, sourcedf_all['FY2023_source'], CI_conpov.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI_conpov.tot_cost.loc[:,'tot_cost'], 2023)
# BC1_conpov = baseCalc1(cv_base, sourcedf_all['FY2023_source'],CI_conpov.tot_cost.loc[:,'total_cost'], AI_conpov.tot_cost.loc[:,'tot_cost'],PSI_conpov.tot_cost_cwi, PSI_conpov.tot_cost_nocwi)
# LCT_conpov = LCT(cvdfdict_all['FY2023_CV'], sourcedf_all['FY2023_source'], BC1_conpov.final_ad_target, BC1_conpov.final_ad_targ_perstud, 2023)
# BC2_conpov = baseCalc2(sourcedf_all['FY2023_source'], tierdict_all['FY2023_tier'], LCT_conpov.adj_base_fund_min, LCT_conpov.fin_adj_lct, LCT_conpov.fin_res, LCT_conpov.fin_perc_ad, BC1_conpov.final_ad_target, LCT_conpov.lcp, 2023, LCT_conpov.bfm, conpov=True)
      


















