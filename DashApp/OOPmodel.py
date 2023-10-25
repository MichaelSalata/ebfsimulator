# -*- coding: utf-8 -*-
"""
Created on Tue Aug 15 13:58:20 2023

@author: Micaelan Valesky
"""

import pandas as pd
import numpy as np
import os
import re
from decimal import Decimal, getcontext
# set decimal precision to 15 to match excel
#getcontext().prec = 15

#THIS IS UPDATING AS OF 9/25, CODE WILL NOT RUN RIGHT NOW
#path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Data\CleanData\Inputs\DistrictLevel"
absolutePath = os.path.dirname(os.path.realpath('__file__'))
relPath = r'..\Data\CleanData\Inputs\DistrictLevel'
path = os.path.join(absolutePath, relPath)
folders = os.listdir(path)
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
        #read in only source data files
        if "clean" in file:
            df = pd.read_csv(f"{path}\{folder}\{file}")
            #trim file title
            keyname = file.removesuffix('_clean.csv')
            keyname = keyname.removeprefix(f'FY20{year}_')
            if "il_" in keyname:
                keyname = keyname.removeprefix(f"il_fy{year}_")
            #sort by ID
            df = df.sort_values(by='distid', ignore_index=True)
            #make dict for big dictionary
            
            tempdict[keyname] = df
            
            #slap that dict in a dict
            
        sourcedf_all[rootkey] = tempdict
        
#adding "1 = FY 22 % of Adequacy < 90%" column from PSI
relPath = r"..\Data\RawData\EBFCalcWorkbooks\EBFUnlocked_2023-07-20.xlsx"
path = os.path.join(absolutePath, relPath)
sourcedf_all['FY2023_source']['adequacy<90'] = ((pd.read_excel(r'C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Data\RawData\EBFCalcWorkbooks\EBFUnlocked_2023-07-20.xlsx',
                                                             sheet_name='Per Student Investments',
                                                             skiprows=5,
                                                             usecols="A,BM")).sort_values(by='District ID')).rename(columns={'District ID' : 'distid',
                                                                                                                             '1 = FY 22 % of Adequacy < 90%' : 'adequacy<90'})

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
                            'summer_sch' : cvdf['AIlowincomeCV'].iloc[0,4]}
        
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
        self.CTfte = 99
        self.CTcost = 99
        self.SPfte = 00
        self.SPcost = 99
        self.IFfte = 99
        self.IFcost = 99
        self.TUTfte = 99
        self.TUTcost = 99
        self.Nurfte = 99
        self.Nurcost = 99
        self.GCfte = 99
        self.GCcost = 99
        self.SuAfte = 99
        self.SuAcost = 99
        self.Libfte = 99
        self.Libcost = 99
        self.LibAfte = 99
        self.LibAcost = 99
        self.Prinfte = 99
        self.Princost = 99
        self.APfte = 99
        self.APcost = 99
        self.SSSfte = 99
        self.SSScost = 99
        # FTE for special population "teacher" positions
        self.CIsubTCDfte = pd.Series(AIsubTCD,name='spec_pop_teach_fte')
        self.CIIAfte = AIfteIA
        self.CIteachfte = 99
        self.Subcost = 99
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
        
        #TODO: remember to come back to the FTE for core investment
        #   special population teacher positions -> requires additional investments calc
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
        
        #merge dist id and dist name to attributes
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
            
            
        
    
    # def test(self, CIinvestPrefix):
    #     print(dir(self.cv))
    #     blah = [i for i in dir(self.cv) if i.startswith(f'{CIinvestPrefix}')]
    #     print(blah)
    
    # def run(self):
        
    #     def fteStaffCalc(emptyDict, selfInvestPrefix):
    #         gradestr2 = ['elem_pk_5', 'mid_6_8', 'hs_9_12']
            
    #         for i,gsi2 in enumerate(gradestr2):
    #             emptyDict[gsi2] = pd.DataFrame(np.floor((self.source['enroll_all'].loc[:,f'enroll_school_{gsi2}'] / selfInvestPrefix[f'{gsi2}'])*100)/100)
    #             emptyDict[gsi2] = emptyDict[gsi2].rename(columns={f'enroll_school_{gsi2}' : f'{gsi2}'})
    #         return emptyDict # no longer empty, despite name

    #     def fteStaffCost(fteDict, selfSalaryPrefix, outputColName):
    #         """
            

    #         Parameters
    #         ----------
    #         fteDict : dict
    #             DESCRIPTION.
    #         CVSalType : attribute
    #             Either 'self.[position prefix]avgsalary' or 'self.[position prefix]assumedsalary'.
    #             E.g. -> 'CTavgsalary' or 'schSiteStaffassumedsalary'
    #         outputColName : str
    #             Name of the output column. E.g. -> 'LibrarianCost'.

    #         Returns
    #         -------
    #         cost : pd dataframe
    #             Single column dataframe of position's cost across schools.

    #         """
            
    #         cost = pd.DataFrame(np.floor(((fteDict['elem_pk_5'].iloc[:,0] * selfSalaryPrefix['elem_pk_5'])# dfdict[CVdfname].iloc[0,CVColidx])
    #                               + (fteDict['mid_6_8'].iloc[:,0] * selfSalaryPrefix['mid_6_8'])
    #                               + (fteDict['hs_9_12'].iloc[:,0] * selfSalaryPrefix['hs_9_12']))*100)/100,
    #                                           columns = [outputColName])
    #         return cost
        
        
        
    #     gradestrings = ['k_3', '4_8', '9_12']
    #     fte_coreteacher = {}
        
    #     # WHAT DOES THIS CALCULATION DO?
    #     #   -> floor((LI ase from enroll-li[li] of respective grade window DIVIDED BY
    #     #       class size of that li grade window) PLUS (non-LI ase from
    #     #       enroll-li[noli] of grade window DIVIDED by class size of grade window)
    #     #       MULTIPLIED BY 100) DIVIDED BY 100
    #     LIcv = [self.cv.classsizek_3_li, self.cv.classsize4_8_li, self.cv.classsize9_12_li]
    #     nonLIcv = [self.cv.classsizek_3_noli, self.cv.classsize4_8_noli, self.cv.classsize9_12_noli]
        
    #     for i,gsi in enumerate(gradestrings):
    #         fte_coreteacher[gsi] =  pd.DataFrame(np.floor(((self.source['enroll_li'][f'enroll_{gsi}_li'] / LIcv[i]) +
    #                                         (self.source['enroll_li'].loc[:,f'enroll_{gsi}_noli'] / nonLIcv[i]))*100)/100,
    #                                             columns = [f'{gsi}'])

    #     self.CTfte = fte_coreteacher
    #     # Core teacher cost
    #     self.CTcost = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary['elem_pk_5'])
    #                                         + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary['mid_6_8'])
    #                                         + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary['hs_9_12']))
    #                                         * 100) / 100, columns = ['coreteacher'])


    #     # Specialist teacher FTE
    #     self.SPedfte = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.SPinvestments['elem_pk_5'])
    #                                             + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.SPinvestments['mid_6_8'])
    #                                             + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.SPinvestments['hs_9_12']))
    #                                             * 100) / 100, columns = ['fte_spec_teach'])

    #     # = fte_coreteacher['grade']*avgsalaryCV[0 or 1]*CIinvestmentsCV[0, 1, or 2]
    #     # Specialist teacher cost
    #     self.SPedcost = pd.DataFrame(np.floor(((self.CTfte['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary['elem_pk_5'] * self.cv.SPinvestments['elem_pk_5'])
    #                                               + (self.CTfte['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary['mid_6_8'] * self.cv.SPinvestments['mid_6_8'])
    #                                               + (self.CTfte['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary['hs_9_12'] * self.cv.SPinvestments['hs_9_12']))
    #                                             * 100) / 100, columns = ['SpecTeachCost'])
        
    #     # FTE Instructional Facilitator
    #     # making a function for this section, as the same math is repeated
    #     fte_instruc_facil = {}
    #     self.IFfte = fteStaffCalc(fte_instruc_facil, self.cv.IFinvestments)

    #     #TODO: fix rounding settings for pandas

    #     self.IFcost = fteStaffCost(self.IFfte, self.cv.CTavgsalary,
    #                                'InstructFacilCost')
          
    #     # FTE Core Intervention Teacher (tutor)
    #     fte_tutor = {}
    #     self.TUTfte = fteStaffCalc(fte_tutor, self.cv.CITinvestments)
    #     self.TUTcost = fteStaffCost(self.TUTfte, self.cv.CTavgsalary, 'TutorCost')

    #     #TODO: remember to come back to the FTE for core investment
    #     #   special population teacher positions -> requires additional investments calc

    #     # FTE Guidance Counselor
    #     fte_guide = {}
    #     self.GCfte = fteStaffCalc(fte_guide, self.cv.GCinvestments)
    #     self.GCcost = fteStaffCost(self.GCfte, self.cv.GCavgsalary, "GuidanceCounselorCost")

    #     # FTE Nurse
    #     fte_nurse = {}
    #     self.Nurfte = fteStaffCalc(fte_nurse, self.cv.Nurinvestments)
    #     self.Nurcost = fteStaffCost(self.Nurfte, self.cv.Nuravgsalary, 'NurseCost')

    #     # FTE Supervisory Aide
    #     fte_super_aide = {}
    #     self.SuAfte = fteStaffCalc(fte_super_aide, self.cv.SuAinvestments)
    #     self.SuAcost = fteStaffCost(self.SuAfte, self.cv.IAassumedsalary, "SupervisoryAideCost")

    #     # FTE Librarian
    #     fte_librarian = {}
    #     self.Libfte = fteStaffCalc(fte_librarian, self.cv.Libinvestments)
    #     self.Libcost = fteStaffCost(self.Libfte, self.cv.LibMedavgsalary, 'LibrarianCost')

    #     # FTE Librarian Aide / Media Tech
    #     fte_libaid_medtec = {}
    #     self.LibAfte = fteStaffCalc(fte_libaid_medtec, self.cv.LibAinvestments)
    #     self.LibAcost = fteStaffCost(self.LibAfte, self.cv.IAassumedsalary,
    #                                       'LibrarianAide_MediaTechCost')

    #     # FTE Principal
    #     fte_principal = {}
    #     self.Prinfte = fteStaffCalc(fte_principal, self.cv.Prininvestments)
    #     self.Princost = fteStaffCost(self.Prinfte, self.cv.Prinavgsalary, 'PrincipalCost')

    #     # FTE Assistant Principal
    #     fte_asprincipal = {}
    #     self.APfte = fteStaffCalc(fte_asprincipal, self.cv.APinvestments)
    #     self.APcost = fteStaffCost(self.APfte, self.cv.APavgsalary,
    #                                     'AssistantPrincipalCost')

    #     # FTE School Site Staff
    #     fte_schsite = {}
    #     self.SSSfte = fteStaffCalc(fte_schsite, self.cv.SSSinvestments)
    #     self.SSScost = fteStaffCost(self.SSSfte, self.cv.SSSassumedsalary,
    #                                 'SchoolSiteStaffCost')

    #     # FTE for Core Investment "Teacher" Positions
    #     fte_CIteachpos = (self.CTfte['k_3'].iloc[:,0] + self.CTfte['4_8'].iloc[:,0] +
    #                       self.CTfte['9_12'].iloc[:,0] + self.Nurfte['elem_pk_5'].iloc[:,0] +
    #                       self.Nurfte['hs_9_12'].iloc[:,0] + self.Nurfte['mid_6_8'].iloc[:,0] +
    #                       self.TUTfte['elem_pk_5'].iloc[:,0] + self.TUTfte['hs_9_12'].iloc[:,0] +
    #                       self.TUTfte['mid_6_8'].iloc[:,0] + self.IFfte['elem_pk_5'].iloc[:,0] +
    #                       self.IFfte['hs_9_12'].iloc[:,0] +
    #                       self.IFfte['mid_6_8'].iloc[:,0])

    #     # total cost - INCOMPLETE WITHOUT "TEACHER" POSITIONS
    #     total = [self.APcost.iloc[:,0], self.GCcost.iloc[:,0],
    #             self.IFcost.iloc[:,0], self.LibAcost.iloc[:,0],
    #             self.Libcost.iloc[:,0], self.Nurcost.iloc[:,0],
    #             self.Princost.iloc[:,0],
    #             self.SSScost.iloc[:,0], self.SPedcost.iloc[:,0],
    #             self.SuAcost.iloc[:,0], self.TUTcost.iloc[:,0],
    #             self.CTcost.iloc[:,0]]
        
    #     #merge dist id and dist name to attributes
    #     attributes = vars(self)
    #     distDescriptors = self.source['enroll_all'].iloc[:,0:2]
    #     for key in attributes.keys():
    #         if type(attributes[key]) is dict:
    #             for i in attributes[key].keys():
    #                 attributes[key][i] = pd.merge(distDescriptors,
    #                                               attributes[key][i],
    #                                               left_index=True,
    #                                               right_index=True)
    #         elif key != 'cv' and key != 'source':
    #             attributes[key] = pd.merge(distDescriptors,
    #                                        attributes[key],
    #                                         left_index=True,
    #                                         right_index=True)
            
            
    #     return self
    


#TODO: DECIDE HOW TO INIT CALCS; CHOOSE MOST RECENT YEAR?
# basecv = controlvar(cvdfdict)
# initCI = coreInvestments(basecv, sourcedf)
# mutableCI = coreInvestments(basecv, sourcedf)

#TODO: REMEMBER TO MERGE / DO ALL CALCS ON DISTID, AS SOME SOURCE
#   DATA WILL BE MISSING (LEN(SOURCE) < LEN(CALCTABLE))


class additionalInvestments():
    
    def __init__(self, cvdf_object, sourcedf):
        #getcontext().prec = 5
        self.cv = cvdf_object
        self.source = sourcedf
        self.tot_ase = pd.concat([self.source['enroll_all']['tot_ase'], self.source['enroll_all'].loc[:,'distid':'distname']], axis=1)
        self.li_enroll = pd.concat([self.source['enroll_li']['dhs_final'], self.source['enroll_li'].loc[:,'distid':'distname']], axis=1)
        self.el_enroll = pd.concat([self.source['enroll_el']['el_final'], self.source['enroll_li'].loc[:,'distid':'distname']], axis=1)
        self.INTERfte_li = 99
        self.INTERcost_li = 99
        self.PupSupfte_li = 99
        self.PupSupcost_li = 99
        self.EXTfte_li = 99
        self.EXTcost_li = 99
        self.SUMMERfte_li = 99
        self.SUMMERcost_li = 99
        self.INTERfte_el = 99
        self.INTERcost_el = 99
        self.PupSupfte_el = 99
        self.PupSupcost_el = 99
        self.EXTfte_el = 99
        self.EXTcost_el = 99
        self.SUMMERfte_el = 99
        self.SUMMERcost_el = 99
        self.CTfte_el = 99
        self.CTcost_el = 99
        self.SPedfte_sp = 99
        self.SPedcost_sp = 99
        self.IAfte_sp = 99
        self.IAcost_sp = 99
        self.Psychfte_sp = 99
        self.Psychcost_sp = 99
        self.tot_cost = 99
        self.SubTCDfte = 99
        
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
        def FTEcalc(enroll_attrib, control_studtofte):
            
            result = pd.Series(np.floor(np.float32((enroll_attrib.iloc[:,0] / control_studtofte))*100)/100)
            result = result.rename('count_FTE')
            result = pd.concat([result, enroll_attrib.iloc[:,1:]], axis=1)
            return result
        
        # original, no float modification : abs diff from excel = 19883
        # def FTEcalc(enroll_attrib, control_studtofte):
            
        #     result = np.floor((enroll_attrib.iloc[:,0] / control_studtofte)*100)/100
        #     result = result.rename('count_FTE')
        #     result = pd.concat([result, enroll_attrib.iloc[:,1:]], axis=1)
        #     return result
        
        #closest? abs diff from excel = 15956
        #Define function for total cost of FTE calculation
        # def Costcalc(fteResult, salary):
        #     result = pd.Series(np.floor(np.round((fteResult.loc[:,'count_FTE'] * salary['sub_k_12']), decimals=20)*100)/100)
        #     result = result.rename('cost_FTE')
        #     result = pd.concat([result, fteResult.iloc[:,1:]], axis=1)
        #     return result
        
        #fiddle with this : abs diff from excel = 15947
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
        
        # Intervention Teacher FTE (Low Income)
        self.INTERfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['intervention'])
        # Intervention Teacher Cost
        self.INTERcost_li = Costcalc(self.INTERfte_li, self.cv.CTavgsalary)
        
        # Pupil Support Staff FTE (Low Income)
        self.PupSupfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['pupil_support'])
        # Pupil Support Staff Cost
        self.PupSupcost_li = Costcalc(self.PupSupfte_li, self.cv.CTavgsalary)
        
        # Extended Day Teacher FTE (low income)
        self.EXTfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['ext_day'])
        # Extended Day Teacher Cost (low income)
        self.EXTcost_li = Costcalc(self.EXTfte_li, self.cv.CTavgsalary)
        
        # FTE Summer School Teacher (low income)
        self.SUMMERfte_li = FTEcalc(self.li_enroll, self.cv.AIlowincome['summer_sch'])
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
        self.tot_cost = np.sum([self.Psychcost_sp.loc[:,'cost_FTE'],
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
                               axis=0)
        
        # FTE for Substitute Teacher Cost Determination "Teacher Salary"
        self.SubTCDfte = np.sum([self.SPedfte_sp.loc[:,'count_FTE'],
                                  self.CTfte_el.loc[:,'count_FTE'],
                                  self.SUMMERfte_el.loc[:,'count_FTE'],
                                  self.EXTfte_el.loc[:,'count_FTE'],
                                  self.INTERfte_el.loc[:,'count_FTE'],
                                  self.SUMMERfte_li.loc[:,'count_FTE'],
                                  self.EXTfte_li.loc[:,'count_FTE'],
                                  self.INTERfte_li.loc[:,'count_FTE']], axis=0)
        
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
        if year == 2023:
            self.adequacy90 = self.source['adequacy<90']
        
        self.tot_sal_cost_nosub = CItotsalcost_nosub
        self.tot_sp_pop_salary_cost = AItotcost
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
            
            if year == 2023:
                # get indices of 1s and 0s
                index1 = [index for index,value in enumerate(self.adequacy90.loc[:,'adequacy<90']) if value == 1]
                index0 = [index for index,value in enumerate(self.adequacy90.loc[:,'adequacy<90']) if value == 0]
                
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
        
        self.totalCosts = pd.concat([self.tot_cost,
                                      self.tot_cost_cwi,
                                      self.tot_cost_nocwi,
                                      self.pk_5_enroll.iloc[:,1:]],
                                    axis=1)
        

class baseCalc1():
    
    def __init__(self, cvdf_object, sourcedata, CItot, AItot, PSItotcwi,
                 PSItotnocwi):
        
        self.cv = cvdf_object
        self.source = sourcedata
        self.CItot = CItot
        self.AItot = AItot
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
        
        self.allAdequacy = pd.concat([self.ad_target,
                                      self.reg_factor,
                                      self.final_ad_target,
                                      self.final_ad_targ_perstud,
                                      self.enrollment.iloc[:,1:]],
                                     axis=1)
        
        
        
        
        
        
        
        
        
        
        

        


















