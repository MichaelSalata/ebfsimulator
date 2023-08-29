# -*- coding: utf-8 -*-
"""
Created on Tue Aug 15 13:58:20 2023

@author: Micaelan Valesky
"""

import pandas as pd
import numpy as np
import os

path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs\ILFY23"
files = os.listdir(path)

cvdfdict = {}
for file in files:
    #read in cv files
    if "controlvariable" in file:
        df = pd.read_csv(f"{path}\{file}")
        #trim file title
        keyname = file.removesuffix('_controlvariable.csv')
        keyname = f"{keyname}CV"
        #slap that in a df dict
        cvdfdict[keyname] = df
        
sourcedf = {}
for file in files:
    #read in file
    if ("il" in file) | ("clean" in file):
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
    
        sourcedf[keyname] = df

class controlvar():
    

    def __init__(self, cvdf):
        # class size variables #############################
        self.classsizek_3_li = cvdf['CIclasssizeCV'].iloc[0,1]
        self.classsizek_3_noli = cvdf['CIclasssizeCV'].iloc[0,2]
        self.classsize4_8_li = cvdf['CIclasssizeCV'].iloc[1,1]
        self.classsize4_8_noli = cvdf['CIclasssizeCV'].iloc[1,2]
        self.classsize9_12_li = cvdf['CIclasssizeCV'].iloc[1,1]
        self.classsize9_12_noli = cvdf['CIclasssizeCV'].iloc[1,2]
        
        # prototypical school variables ####################
        self.protoschpk_5 = cvdf['protoschoolCV'].iloc[0,1]
        self.protosch6_8 = cvdf['protoschoolCV'].iloc[1,1]
        self.protosch9_12 = cvdf['protoschoolCV'].iloc[2,1]   
        
        # CI investments variables #########################
        #   Instructional Facilitator
        self.IFinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,2]
        self.IFinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,2]
        self.IFinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,2]
        
        #   Specialists percent of core teachers
        self.SPinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,1]
        self.SPinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,1]
        self.SPinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,1]
        
        #   Core Intervention Teacher
        self.CITinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,3]
        self.CITinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,3]
        self.CITinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,3]
        
        #   Guidance Counselor
        self.GCinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,4]
        self.GCinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,4]
        self.GCinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,4]
        
        #   Nurse
        self.Nurinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,5]
        self.Nurinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,5]
        self.Nurinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,5]
        
        #   Supervisory Aide
        self.SuAinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,6]
        self.SuAinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,6]
        self.SuAinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,6]
        
        #   Librarian
        self.Libinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,7]
        self.Libinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,7]
        self.Libinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,7]
        
        #   Librarian Aide
        self.LibAinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,8]
        self.LibAinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,8]
        self.LibAinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,8]
        
        #   Principal
        self.Prininvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,9]
        self.Prininvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,9]
        self.Prininvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,9]
        
        #   Assistant Principal
        self.APinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,10]
        self.APinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,10]
        self.APinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,10]
        
        #   School Site Staff
        self.SSSinvestments_elem_pk_5 = cvdf['CIinvestmentsCV'].iloc[0,11]
        self.SSSinvestments_mid_6_8 = cvdf['CIinvestmentsCV'].iloc[1,11]
        self.SSSinvestments_hs_9_12 = cvdf['CIinvestmentsCV'].iloc[2,11]
        
        # average salary variables #########################
        # for ease of calling later, there is some redundancy here
        #   avg salary is binned as k-8, 9-12, though calcs are based on
        #   either pk-5, 6-8, 9-12. Redundancy in attributes here is
        #   easier for looping later, and comp time for this is miniscule
        #   TODO: REMEMBER THIS NOTE WHEN MAKING SLIDERS/FILTERS
        #   EVEN IF PK IS IN VARIABLE NAME, IS NOT INCLUDED IN SALARY AVG
        
        #   Core Teacher
        self.CTavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,1]
        self.CTavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,1]
        self.CTavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,1]
        
        #   Guidance Counselor
        self.GCavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,2]
        self.GCavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,2]
        self.GCavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,2]
        
        #   Social Worker
        self.SWavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,3]
        self.SWavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,3]
        self.SWavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,3]
        
        #   School Psychologist
        self.Psychavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,4]
        self.Psychavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,4]
        self.Psychavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,4]
        
        #   Librarian / Media Specialist
        self.LibMedavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,5]
        self.LibMedavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,5]
        self.LibMedavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,5]
        
        #   Nurse
        self.Nuravgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,6]
        self.Nuravgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,6]
        self.Nuravgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,6]
        
        #   Principal
        self.Prinavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,7]
        self.Prinavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,7]
        self.Prinavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,7]
        
        #   Assistant Principal
        self.APavgsalary_elem_pk_5 = cvdf['avgsalaryCV'].iloc[0,8]
        self.APavgsalary_mid_6_8 = cvdf['avgsalaryCV'].iloc[0,8]
        self.APavgsalary_hs_9_12 = cvdf['avgsalaryCV'].iloc[1,8]
        
        #   School Site Staff
        self.SSSassumedsalary_elem_pk_5 = cvdf['assumedsalaryCV'].iloc[0,1]
        self.SSSassumedsalary_mid_6_8 = cvdf['assumedsalaryCV'].iloc[0,1]
        self.SSSassumedsalary_hs_9_12 = cvdf['assumedsalaryCV'].iloc[1,1]
        
        #   Non-Instructional Assistant and Instructional Assistant
        self.InstructAssist_elem_pk_5 = cvdf['assumedsalaryCV'].iloc[0,2]
        self.InstructAssist_mid_6_8 = cvdf['assumedsalaryCV'].iloc[0,2]
        self.InstructAssist_hs_9_12 = cvdf['assumedsalaryCV'].iloc[1,2]

# maybe I should make each control var type a subclass, inheriting cvdf['table'],
#   and just setting the iloc?

class coreInvestments():
    
    def __init__(self, cvobject, sourceData):
        self.cv = cvobject
        self.source = sourceData
        
    def run(self):
        
        def fteStaffCalc(emptyDict, CIinvestRolePrefix):
            gradestr2 = ['elem_pk_5', 'mid_6_8', 'hs_9_12']
            for i,gsi2 in enumerate(gradestr2):
                emptyDict[gsi2] = pd.DataFrame(np.floor((self.source['enroll_all'].loc[:,f'enroll_school_{gsi2}']
                                                                / f'{self}.{CIinvestRolePrefix}_{gsi2}')*100)/100) # will e.g. self.f'{CIinvrole}_{gradestr2}' work?
                emptyDict[gsi2] = emptyDict[gsi2].rename(columns={f'enroll_school_{gsi2}' : f'{gsi2}'})
            return emptyDict # no longer empty, despite name

        def fteStaffCost(fteDict, CVSalType, outputColName):
            """
            

            Parameters
            ----------
            fteDict : dict
                DESCRIPTION.
            CVSalType : str
                Either '[position prefix]avgsalary' or '[position prefix]assumedsalary'.
                E.g. -> 'CTavgsalary' or 'schSiteStaffassumedsalary'
            outputColName : str
                Name of the output column. E.g. -> 'LibrarianCost'.

            Returns
            -------
            cost : pd dataframe
                Single column dataframe of position's cost across schools.

            """
            cost = pd.DataFrame(np.floor(((fteDict['elem_pk_5'].iloc[:,0] * f'{self}.{CVSalType}_elem_pk_5')# dfdict[CVdfname].iloc[0,CVColidx])
                                  + (fteDict['mid_6_8'].iloc[:,0] * f'{self}.{CVSalType}_mid_6_8')
                                  + (fteDict['hs_9_12'].iloc[:,0] * f'{self}.{CVSalType}_hs_9_12'))*100)/100,
                                              columns = [outputColName])
            return cost
        
        
        
        gradestrings = ['k_3', '4_8', '9_12']
        fte_coreteacher = {}
        
        # WHAT DOES THIS CALCULATION DO?
        #   -> floor((LI ase from enroll-li[li] of respective grade window DIVIDED BY
        #       class size of that li grade window) PLUS (non-LI ase from
        #       enroll-li[noli] of grade window DIVIDED by class size of grade window)
        #       MULTIPLIED BY 100) DIVIDED BY 100
        LIcv = [self.cv.classsizek_3_li, self.cv.classsize4_8_li, self.cv.classsize9_12_li]
        nonLIcv = [self.cv.classsizek_3_noli, self.cv.classsize4_8_noli, self.cv.classsizeno9_12_li]
        
        for i,gsi in enumerate(gradestrings):
            fte_coreteacher[gsi] =  pd.DataFrame(np.floor(((self.source['enroll_li'][f'enroll_{gsi}_li'] /
                                              LIcv[i]) +
                                            (self.source['enroll_li'].loc[:,f'enroll_{gsi}_noli'] /
                                              nonLIcv))*100)/100,
                                                columns = [f'{gsi}'])

        # Core teacher cost
        coreteacher_cost = pd.DataFrame(np.floor(((fte_coreteacher['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary_elem_pk_5)
                                            + (fte_coreteacher['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary_mid_6_8)
                                            + (fte_coreteacher['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary_hs_9_12))
                                            * 100) / 100, columns = ['coreteacher'])


        # Specialist teacher FTE
        fte_spec_teach = pd.DataFrame(np.floor(((fte_coreteacher['k_3'].loc[:,'k_3'] * self.cv.SPinvestments_elem_pk_5)
                                                + (fte_coreteacher['4_8'].loc[:,'4_8'] * self.cv.SPinvestments_mid_6_8)
                                                + (fte_coreteacher['9_12'].loc[:,'9_12'] * self.cv.SPinvestments_hs_9_12))
                                                * 100) / 100, columns = ['fte_spec_teach'])

        # = fte_coreteacher['grade']*avgsalaryCV[0 or 1]*CIinvestmentsCV[0, 1, or 2]
        # Specialist teacher cost
        spec_teach_cost = pd.DataFrame(np.floor(((fte_coreteacher['k_3'].loc[:,'k_3'] * self.cv.CTavgsalary_elem_pk_5 * self.cv.SPinvestments_elem_pk_5)
                                                  + (fte_coreteacher['4_8'].loc[:,'4_8'] * self.cv.CTavgsalary_mid_6_8 * self.cv.SPinvestments_mid_6_8)
                                                  + (fte_coreteacher['9_12'].loc[:,'9_12'] * self.cv.CTavgsalary_hs_9_12 * self.cv.SPinvestments_hs_9_12))
                                                * 100) / 100, columns = ['SpecTeachCost'])
        
        # FTE Instructional Facilitator
        # making a function for this section, as the same math is repeated
        fte_instruc_facil = {}
        fte_instruc_facil = fteStaffCalc(fte_instruc_facil, 'IFinvestments')

        #TODO: fix rounding settings for pandas

        instruc_facil_cost = fteStaffCost(fte_instruc_facil, 'CTavgsalary', 'InstructFacilCost')
          
        # FTE Core Intervention Teacher (tutor)
        fte_tutor = {}
        fte_tutor = fteStaffCalc(fte_tutor, 'CITinvestments')
        tutor_cost = fteStaffCost(fte_tutor, 'CTavgsalary' 'TutorCost')

        #TODO: remember to come back to the FTE for core investment
        #   special population teacher positions -> requires additional investments calc

        # FTE Guidance Counselor
        fte_guide = {}
        fte_guide = fteStaffCalc(fte_guide, 'GCinvestments')
        guidance_cost = fteStaffCost(fte_guide, 'GCavgsalary' "GuidanceCounselorCost")

        # FTE Nurse
        fte_nurse = {}
        fte_nurse = fteStaffCalc(fte_nurse, 'Nurinvestments')
        nurse_cost = fteStaffCost(fte_nurse, "Nuravgsalary" 'NurseCost')

        # FTE Supervisory Aide
        fte_super_aide = {}
        fte_super_aide = fteStaffCalc(fte_super_aide, 'SuAinvestments')
        super_aide_cost = fteStaffCost(fte_super_aide, 'InstructAssist', "SupervisoryAideCost")

        # FTE Librarian
        fte_librarian = {}
        fte_librarian = fteStaffCalc(fte_librarian, 'Libinvestments')
        librarian_cost = fteStaffCost(fte_librarian, 'LibMedavgsalary', 'LibrarianCost')

        # FTE Librarian Aide / Media Tech
        fte_libaid_medtec = {}
        fte_libaid_medtec = fteStaffCalc(fte_libaid_medtec, 'LibAinvestments')
        libaid_medtec_cost = fteStaffCost(fte_libaid_medtec, 'InstructAssist',
                                          'LibrarianAide_MediaTechCost')

        # FTE Principal
        fte_principal = {}
        fte_principal = fteStaffCalc(fte_principal, 'Prininvestments')
        principal_cost = fteStaffCost(fte_principal, 'Prinavgsalary', 'PrincipalCost')

        # FTE Assistant Principal
        fte_asprincipal = {}
        fte_asprincipal = fteStaffCalc(fte_asprincipal, 'APinvestments')
        asprincipal_cost = fteStaffCost(fte_asprincipal, 'APavgsalary',
                                        'AssistantPrincipalCost')

        # FTE School Site Staff
        fte_schsite = {}
        fte_schsite = fteStaffCalc(fte_schsite, 'SSSinvestments')
        schsite_cost = fteStaffCost(fte_schsite, 'SSSassumedsalary', 1,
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
























