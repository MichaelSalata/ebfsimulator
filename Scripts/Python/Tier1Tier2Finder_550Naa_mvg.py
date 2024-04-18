# -*- coding: utf-8 -*-
"""
EBF Base Calculation Script

Purpose:    Establish code that solves the missing tier 1 target ratio and 
            tier 2 funding allocation rates.
            
            This is meant to be a starting point for Micaelan to finish
            the EBF calculations. In "NOTES" I provide a broad overview, and
            the comments throughout note the steps and the variables needed.
            
Output:     1)  A sum of selected variables to compare against the EBF Offical
                Calcluation variables;
            2)  Selected Tier statistics to compare against the EBF Offical
                Calculation tier statistics, including target rates, 
                district counts, funding allocation rates, and max tier funding 
                per student).
                                            
##############################################################################
##############################################################################
                                         
NOTES: 
    
1) INPUT DATA
                   
The files used below were manually copy and pasted and cleaned from the EBF 
Official Calculation files. 

-   IsbeEbfBaseCalcFY## is the BaseCalc sheet, minus
    the last two the columns (Rep no. and Senator no.) and blank columns.
 
-   IsbeEbfLocalCapRatioCappedFY## contain the local capacity percentage capped 
    at 90% variable and the previous year's gross funding minimum variable from 
    the Local Capacity Target sheet. 
    
2) ROUNDING

The rounding seen below was the result of an ad hoc method of manually
changing the rounding to find the smallest difference between the offical 
calculations and my calculations.

TO ADD ###########################################################

An overview of steps for Micaelan + Data needed (+sheets)

Step 1. Final Adequacy Gap
    
##############################################################################
##############################################################################

"""



import pandas as pd
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.optimize import minimize_scalar
import os
    
# Set paths
# absolutePath = os.path.dirname(os.path.realpath('__file__'))
# FileFolderPath = r'..\..\Data\CleanData\RawData\EBFCalcWorkbooks'
# FileFolderPath = os.path.join(absolutePath, FileFolderPath)
# SaveFolderPath = r'..\Information'
# SaveFolderPath = os.path.join(absolutePath, SaveFolderPath)

FileFolderPath = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Data\RawData\EBFCalcWorkbooks"
SaveFolderPath = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\Information"

# Looping through the years (YY)

for FY in [24]:

    # Joining Base Calc variables with Local Capity Target
    
    EbfBaseCalc = pd.read_excel(FileFolderPath+r"\IsbeEbfBaseCalcFY"+str(FY)+".xlsx")
    LocalCapCapped = pd.read_csv(FileFolderPath+r"\IsbeEbfLocalCapRatioCappedFY"+str(FY)+".csv")
    
    EbfBaseCalc = pd.merge(EbfBaseCalc, LocalCapCapped, left_on='District ID', right_on='District ID')
    
    # Cleaning and renaming the variables (keeping the original variables "Orig")
    FY1 = FY
    print("!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!"+str(FY1))
    ColNames = ['OrigDistrictID',
                'OrigDistrictName',
                'OrigCounty',
                'OrigOrganizationType',
                'OrigTotalAse', 
                'OrigCoreInvestmentCost',
                'OrigPerStudentInvestmentCostSubjectToCwi',
                'OrigAdditionalInvestmentsCost',
                'OrigPerStudentInvestmentCostNotSubjectToCwi', 
                'OrigAdequacyTarget',
                'OrigRegionalizationFactorCwi',
                'OrigFinalAdequacyTargetAdjustedForRegionalizationFactor',
                'OrigFinalAdequacyTargetPerStudentAdjustedForRegionalizationFactor',
                'OrigAdjustedLocalCapacityTarget', 
                'OrigAdjustedBaseFundingMinimum',
                'OrigFinalResources', 
                'OrigFinalPercentOfAdequacy', 
                'OrigAdequacyFundingGap',
                'OrigFinalAdequacyLevel', 
                'OrigTierAssignment', 
                'OrigFlagTier1',
                'OrigTier1FundingGap', 
                'OrigTier1Funding', 
                'OrigTier2FundingGap',
                'OrigTier2FundingStep1', 
                'OrigTier2FundingStep2',
                'OrigTier2FundingStep3', 
                'OrigTier1PerStudent',
                'OrigOriginalTier2PerStudent', 
                'OrigFinalTier2PerStudent',
                'OrigTier3PerStudent', 
                'OrigTier4PerStudent', 
                'OrigTier3Funding',
                'OrigTier4Funding', 
                'OrigCalculatedNewFY23FundingTierFunding',
                'OrigFY23TierFundingPerPupil', 
                'OrigGrossBaseFundingMinimum',
                'OrigTotalGrossFY23StateContribution',
                'OrigFY22EbfAdjustments',
                'OrigTotalNetFY23StateContribution', 
                'OrigDistrictName_y', 
                'OrigCounty_y',
                'OrigOrganizationType_y',
                'OrigLocalCapacityPercentageCappedAt90Per',
                'OrigGrossBaseFundingMinimumFY'+str(FY1)]
    
    EbfBaseCalc.columns = ColNames
    
    ##############################################
    ##############################################
    #    
    #   STEP 1: Calculate Final Adequacy Level
    #
    ##############################################
    ##############################################     
    
    #   Final Adequacy Level (Fal) = Final Resources (Fir) / 
    #   Final Adequacy Target Adjusted For Regionalization Factor.
    
    #   Final Adequacy Targeted Adjusted For Regionalization Factor =
    
    #     Core Investment Cost
    #     Per Student Investment Cost (Subject to CWI)
    #     Additional Investment Cost
    #   + Per Student Investment Cost (Not subject to CWI)
    #   --------------------------------------------------
    #   = Final Adequacy Target * Regionalization Factor (CWI).
    
    #   Final Resources =
    #   Adjusted Local Capacity Target + Adjusted Base Funding Minimum
    
    #   Note:
    #   Final Adequacy Level (from what I can tell) is the same as
    #   Final Percent of Adequacy in the Local Capacity Target sheet.
    
    Fat = 'OrigFinalAdequacyTargetAdjustedForRegionalizationFactor'
    Fal = 'OrigFinalAdequacyLevel'
    Fir = 'OrigFinalResources'
    Lcp = 'OrigLocalCapacityPercentageCappedAt90Per'
    
    EbfBaseCalc["FinalAdequacyTarget"] = EbfBaseCalc[Fat].round(2)
        
    EbfBaseCalc["FinalAdequacyLevel"] = EbfBaseCalc[Fal].round(15) 
    
    EbfBaseCalc["FinalResources"] = EbfBaseCalc[Fir].round(2)

    ###########################################################
    ###########################################################
    #
    #   STEP 2: SOLVE THE MISSING TIER 1 TARGET RATIO PROBLEM
    #
    ###########################################################
    ###########################################################
    
    # The problem:
    
    # ISBE does not provide a methodology as to how it determines the tier 1
    # target ratio, which determines the Final Adequacy Level cut off for tier
    # 1 districts. This in turn allows us to calculate tier 2 districts. Any
    # district falling below the tier 1 target ratio is a tier 1 district and 
    # any district falling at that ratio or up to less than 90% is tier 2.
    
    # The legislaiton states the following: "The Tier 1 Target Ratio is the 
    # ratio level that allows for Tier 1 Aggregate Funding to be distributed 
    # with the Tier 1 Allocation Rate" (105 ILCS 5/18-8.15(g)(3)(A)).
    
    # So, we have .5*300 mil funds for Tier 1, and we need to know
    #   how many districts are Tier 1. ISBE uses an optimization algorithm,
    #   or goal seek in excel, to figure this out, as the target ratio
    #   for Tier 1 is not set. Tier 1 allocated funds are to be distributed
    #   at .3 * district's funding gap, for all Tier 1 districts.
    
    # the math for this: NAA = EBFfunds * 0.5
    # sum(t1FundGap) * 0.3 = EBFfunds * 0.5
    # sum(t1FundGap) = (EBFfunds * 0.5) / 0.3
    
    # The aggregate funding gap can be determined before district level
    # funding gaps, since we don't know which tiers will fall into the
    # tier 1 funding gap bucket, which is the tier 1 new appropration allocation
    # (set through the budget process and by the State Legislator) divided by
    # the tier 1 funding allocation rate (set by the state statute, see below).
    
    # Two things will determine how many districts fall into the tier 1 
    # cateogry: adequacy level (also called final percent of the adequacy
    # target) and new appropriation allocation (NAA). Here is what happens to 
    # the number of districts per tier when new appropriation allocation 
    # increases from $300 million to $1 billion, the tier counts would change 
    # accordingly:
        
    # Tiers     NAA at 300m     NAA at 1bn
    #  1.0      384             524
    #  2.0      275             64
    #  3.0       72             99
    #  4.0      196             242
    
    # In fact, at a certain point, for example if the NAA was set to the amount
    # needed to reach full funding by 2027, then paragraph 6 of subsection g
    # of the legislation would kick in and tier 1 districts would not exist.
    # "If, at any point, the Tier 1 Target Ratio is greater than 90%, then all 
    # Tier 1 funding shall be allocated to Tier 2 and no Tier 1 Organizational 
    # Unit's funding may be identified" (105 ILCS 5/18-8.15(g)(6)). With out
    # readjusting the tiering here is what happens when the NAA is set to
    # fully funding the formula.
    
    #    Tiers      TargetRatios  Count
    #      1        0.902881      590.0
    #      2        NaN           NaN
    #      3        NaN           97.0
    #      4        NaN           242.0
        
    
    #**************************************
    # Set the New Appropriation Allocation
    #**************************************
    
    Naa = 500_000_000 # Set at the Minumum Funding Level ($350,000,000), 
                    # $50 million goes to the Property Tax Relief Grant the 
                    # rest goes to the EBF grant.
                    
    #Naa = 1000000000

    #Naa = 4850388661.11/(2027-2024)    # Set at the current Adequacy Funding 
                                        # Gap (Sum of Positive Funding gaps) 
                                        # divided by 3 (years to 2027 target 
                                        # year)

    # PROBLEM: When set at a large enough NAA, Tiers 2 and Tier 3 are 0 which
    #           causes a Value error when compiling the tier statistics.

    # SOLUTION: Add a loop that adds missing tiers.

    #***********************************************
    # Calculate new appropriation allocation by tier
    #***********************************************
    
    T1Naa = Naa * 0.5
    T2Naa = Naa * 0.49
    T3Naa = Naa * 0.009
    T4Naa = Naa * 0.001
    
    # Est. by State statute 105 ILCS 5/18-8.15(g)(1)
    
    #******************************
    # Calculate tier 1 Funding Gap 
    #******************************
    
    T1FG = T1Naa / 0.3

    # Est. by State statute 105 ILCS 5/18-8.15(g)(4)(A)
    
    # Note:
    # You can technically set tier 3 and 4 funding gaps,
    # but I will do this after establishing the tier 1 cut off.
    
    #*******************************
    # Target ratio finder functions!
    #*******************************
    
    # What this does:
    # This finds the the value that produces the smallest possible gap
    # between a tier 1 funding gap calculated by iterating from 0 to 1 and
    # the known tier 1 funding gap (Tier 1 new appropriation allocation /0.3).
    
    # In theory, this should be 0. The summed tier 1 funding gaps should equal
    # the known tier 1 funding gap.
        
    # Define the 'gap' function
    
    Fat = 'OrigFinalAdequacyTargetAdjustedForRegionalizationFactor'
    Fal = 'OrigFinalAdequacyLevel'
    Fir = 'OrigFinalResources'
    Lcp = 'OrigLocalCapacityPercentageCappedAt90Per'
    
    # t1cutoff = np.where(final adequacy level < y, (y * final adequacy target) - final resources)
    
    def Gap(y):
        EbfBaseCalc['T1CutOff'] = np.where(EbfBaseCalc[Fal].astype(float).round(15) < y, (y * EbfBaseCalc[Fat].astype(float).round(2)) - EbfBaseCalc[Fir].astype(float).round(2), 0)
        return EbfBaseCalc['T1CutOff'].sum()
    
    # Define the 'targetratio' function
    
    def TargetRatio(x):
        return np.abs(Gap(x) - T1FG)
    
    
    optimalCutOff = minimize_scalar(TargetRatio, bounds=(0, 1), tol=0) 
    
    #*******************************
    # Calculate Tier 1 Target Ratio 
    #*******************************
    
    T1TR = optimalCutOff.x 

    #*********************
    # Assign tiers
    #*********************
    
    EbfBaseCalc['Tiers'] = np.select(
        [
            EbfBaseCalc[Fal] < T1TR,
            (EbfBaseCalc[Fal] >= T1TR) & (EbfBaseCalc[Fal] < 0.9),
            (EbfBaseCalc[Fal] >= 0.9) & (EbfBaseCalc[Fal] < 1),
            EbfBaseCalc[Fal] >= 1,
        ],
        [1.00, 2.00, 3.00, 4.00],
        default=0,
    )


    #####################################################################
    #####################################################################
    #
    #   STEP 3: SOLVE THE MISSING TIER 2 FUNDING ALLOCATION RATE PROBLEM 
    #
    #####################################################################
    #####################################################################
    
    # The problem:
    
    # ISBE does not provide the excel formula for the tier 2 funding allocation
    # rate. It is in the legislation: "The Tier 2 Allocation Rate is the result 
    # of the following equation: Tier 2 Aggregate Funding, divided by the sum 
    # of the Funding Gaps for all Tier 2 Organizational Units, unless the 
    # result of such equation is higher than 1.0. If the result of such equation 
    # is higher than 1.0, then the Tier 2 Allocation Rate is 1.0. 
    # (105 ILCS 5/18-8.15(g)(4)(B)).
    
    # In hindsight "problem" is an overstatement. The problem is that in order
    # to calculate the tier 2 funding allocation rates we need to be able
    # to determine the tier 1 target ratio.

    #******************************
    # Calculate tier 1 funding gap
    #******************************
    
    EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR.astype(float).round(10) * EbfBaseCalc["FinalAdequacyTarget"].astype(float).round(2)) - EbfBaseCalc["FinalResources"].astype(float).round(2)).astype(float).round(2), 0).astype(float).round(2)

    #******************************
    # Calculate tier 1 funding
    #******************************
    
    EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'].astype(float).round(10) * 0.3, 0).astype(float).round(64)

    #*******************************************************************
    # Calculating tier 1 per pupil max (NOT A NECESSARY CALCULATION)
    #*******************************************************************

    # Note: This isn't used in any calculations but the EBF Official 
    #       Calculation sheet has this statistic. I am collecting it to compare 
    #       for accuracy.

    EbfBaseCalc["Tier1PerPupilFinal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier1Funding"]/EbfBaseCalc["OrigTotalAse"],0)
    
    Tier1PerPupilMax = EbfBaseCalc["Tier1PerPupilFinal"].max()
    
    #******************************
    # Calculate tier 2 funding gap
    #******************************
    
    # Note: The tier 2 funding gap includes tier 1 districts. I will look into this.

    EbfBaseCalc['Tier2FundingGap'] = np.where((EbfBaseCalc['Tiers'] < 3), ((0.9 * EbfBaseCalc[Fat].astype(float).round(64)) - EbfBaseCalc[Fir].astype(float).round(64) - EbfBaseCalc["Tier1Funding"].astype(float).round(64)) * (1 - EbfBaseCalc[Lcp].astype(float).round(64)), 0).astype(float).round(64)
    
    T2FG = EbfBaseCalc['Tier2FundingGap'].sum()
    
    #******************************************
    # Calculate tier 2 funding allocation rate
    #******************************************
        
    T2AR = T2Naa / T2FG
    if T2AR >= 1:
        T2AR = 1
    else:
        T2AR = T2AR
    
    #####################################################################
    #####################################################################
    #
    #   STEP 4: CALCULATE TIER 2, 3, AND 4 FUNDING
    #
    #####################################################################
    #####################################################################

    #******************************************
    # Calculate tier 3 and 4 allocation rates
    #******************************************    
    
    # These are defined in the legislation: "The Tier 3 Allocation Rate is the 
    # result of the following equation: Tier 3 Aggregate Funding, divided by 
    # the sum of the Adequacy Targets of all Tier 3 Organizational Units"
    # (105 ILCS 5/18-8.15(g)(4)(C)). "The Tier 4 Allocation Rate is the result 
    # of the following equation: Tier 4 Aggregate Funding, divided by the sum 
    # of the Adequacy Targets of all Tier 4 Organizational Units"
    # (105 ILCS 5/18-8.15(g)(4)(D)).
    
    # Tier 3
    
    T3FG = EbfBaseCalc.loc[EbfBaseCalc["Tiers"] == 3,"OrigFinalAdequacyTargetAdjustedForRegionalizationFactor"].sum().astype(float).round(2)
    T3AR = T3Naa / T3FG
    
    # Tier 4
    
    T4FG = EbfBaseCalc.loc[EbfBaseCalc["Tiers"] == 4,"OrigFinalAdequacyTargetAdjustedForRegionalizationFactor"].sum().astype(float).round(2)
    T4AR = T4Naa / T4FG
    
    #******************************************
    # Calculate tier 3 funding
    #******************************************  
    
    # This is necessary to complete tier 2 funding calculations, which require
    # the tier 3 maximum per pupil funding
        
    EbfBaseCalc["Tier3Funding"] = np.where(EbfBaseCalc["Tiers"]==3,EbfBaseCalc["FinalAdequacyTarget"]*T3AR.astype(float).round(64),0).astype(float).round(64)
    
    #******************************************
    # Calculate tier 3 maximum per pupil funding
    #******************************************
    
    # This is used in step 2 of 3 of the tier 2 funding calculation.
    
    EbfBaseCalc["Tier3PerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["Tier3Funding"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)
    
    Tier3PerPupilMax = EbfBaseCalc["Tier3PerPupil"].max()
    
    #*******************************************************************
    # Calculate tier 2 funding step 1/3
    #*******************************************************************
    
    EbfBaseCalc["Tier2FundingStep1"] = np.where(EbfBaseCalc["Tiers"] < 3, EbfBaseCalc["Tier2FundingGap"]*T2AR.astype(float).round(64),0).astype(float).round(64)

    #*******************************************************************
    # Calculate tier 2 per pupil original funding
    #*******************************************************************
    
    EbfBaseCalc["Tier2PerPupilOriginal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep1"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)     
    
    #*******************************************************************
    # Calculate tier 2 funding step 2/3
    #******************************************************************* 
    
    EbfBaseCalc["Tier2FundingStep2"] = np.where((EbfBaseCalc["Tiers"] == 2) & (EbfBaseCalc["Tier2PerPupilOriginal"]<Tier3PerPupilMax),Tier3PerPupilMax*EbfBaseCalc["OrigTotalAse"],EbfBaseCalc["Tier2FundingStep1"]).astype(float).round(64)
    
    #*******************************************************************
    # Calculate tier 2 funding step 2 revision
    #*******************************************************************

    Tier2FundingStep2Revised = EbfBaseCalc["Tier2FundingStep1"].sum().astype(float).round(10)/EbfBaseCalc["Tier2FundingStep2"].sum().astype(float).round(10)
    
    #*******************************************************************
    # Calculate tier 2 funding step 3/3
    #*******************************************************************
         
    EbfBaseCalc["Tier2FundingStep3"] = EbfBaseCalc["Tier2FundingStep2"]*Tier2FundingStep2Revised
           
    # Final Tier 2 Per Student
       
    EbfBaseCalc["Tier2PerPupilFinal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep3"]/EbfBaseCalc["OrigTotalAse"],0)

    #*******************************************************************
    # Calculating tier 2 per pupil step 3 max (NOT A NECESSARY CALCULATION)
    #*******************************************************************    

    # This is being calculated to compare against the official 
    # calculation for accuracy.
    
    Tier2PerPupilFinalMax = EbfBaseCalc["Tier2PerPupilFinal"].max()
        
    #******************************************
    # Calculate tier 4 funding
    #******************************************  

    EbfBaseCalc["Tier4Funding"] = np.where(EbfBaseCalc["Tiers"]==4,EbfBaseCalc["FinalAdequacyTarget"]*T4AR.astype(float).round(64),0).astype(float).round(2)

    #*******************************************************************
    # Calculating tier 4 per pupil max (NOT A NECESSARY CALCULATION)
    #*******************************************************************    

    # This is being calculated to compare against the official calculation
    # for accuracy.

    EbfBaseCalc["Tier4PerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["Tier4Funding"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)
    
    Tier4PerPupilMax = EbfBaseCalc["Tier4PerPupil"].max()
    
    #***********************************************************************
    # Adjusting tier 1 and tier 2 funding if tier 1 target ratio is greater
    # than 90%
    #***********************************************************************
    
    # "If, at any point, the Tier 1 Target Ratio is greater than 90%, then all 
    # Tier 1 funding shall be allocated to Tier 2 and no Tier 1 Organizational 
    # Unit's funding may be identified" (105 ILCS 5/18-8.15(g)(6).
    
    # NOTE: NOT ENTIRELY SURE THIS IS HOW THE CALCULATION WOULD LOOK
    
    if T1TR > .9:
        EbfBaseCalc["Tier2FundingStep3"] = EbfBaseCalc["Tier2FundingStep3"] + EbfBaseCalc["Tier1Funding"]
        EbfBaseCalc["Tier1Funding"] = 0
        EbfBaseCalc["Tiers"] = np.where(EbfBaseCalc["Tiers"]<3,2,EbfBaseCalc["Tiers"])
        EbfBaseCalc["Tier2PerPupilFinal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep3"]/EbfBaseCalc["OrigTotalAse"],0)
        Tier2PerPupilFinalMax = EbfBaseCalc["Tier2PerPupilFinal"].max()
        Tier1PerPupilMax = None
    
    #####################################################################
    #####################################################################
    #
    #   STEP 4: CALCULATE NEW FY FUNDING AND GROSS FY STATE CONTRIBUTION
    #
    #####################################################################
    #####################################################################
     
    #******************************************
    # Calculate new FY tier funding
    #******************************************  
    
    EbfBaseCalc["NewFYTierFunding"] = np.floor((EbfBaseCalc["Tier1Funding"] + EbfBaseCalc["Tier2FundingStep3"] + EbfBaseCalc["Tier3Funding"] + EbfBaseCalc["Tier4Funding"])*100)/100
    
    #******************************************
    # Calculate new FY tier funding per pupil
    #******************************************
    
    # This doesn't figure into the calculation. I think it is for purposes of
    # analysis.
        
    EbfBaseCalc["NewFYFundingPerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["NewFYTierFunding"]/EbfBaseCalc["OrigTotalAse"],0).round(64)
         
    #******************************************
    # Calculate gross FY state contribution
    #******************************************  
    
    EbfBaseCalc["GrossFYStateContribution"] = EbfBaseCalc["NewFYTierFunding"] + EbfBaseCalc["OrigGrossBaseFundingMinimumFY"+str(FY1)]
    
    #***********************************************************
    # Calculating sum of positive funding gaps (THIS MAY BE NECESSARY)
    #***********************************************************
    
    # This is the total gap. It isn't used in calculations but we may want
    # to use it down the line. For example, the new approriation allocation
    # needed to fully funded the formula by 2027 is the sum of positive gaps 
    # divided by the years to 2027.
             
    EbfBaseCalc["SumOfPositiveFundingGaps"] = np.where(EbfBaseCalc["OrigAdequacyFundingGap"] > 0,EbfBaseCalc["OrigAdequacyFundingGap"],0)
    
    # OUTPUT TO COMPARE FOR ACCURACY
    
    # TIER DATA: counts, per pupil maxes, target ratios, and allocations
    #            rates.
    
    TiersCount = EbfBaseCalc["Tiers"].value_counts()
    TiersCount = pd.DataFrame(TiersCount)
    
    TiersCount = TiersCount.sort_values('Tiers')

    PerPupil = [Tier1PerPupilMax,Tier2PerPupilFinalMax,Tier3PerPupilMax,Tier4PerPupilMax]
    TargetRatios = [T1TR,.9,1,None]
    AllocationRates = [.3,T2AR,T3AR,T4AR]

    data = {
          "Tiers" : [1,2,3,4],
          "PerPupil" : PerPupil,
          "TargetRatios" : TargetRatios,
          "AllocationRates" : AllocationRates}
    
    TierData = pd.DataFrame(data)
    TierData = TierData.merge(TiersCount, how = "left", left_on='Tiers', right_on='Tiers')
    
    # Summed data
    
    Sumpelstiltskin = []
    for col in EbfBaseCalc.columns:
        if EbfBaseCalc[str(col)].dtypes == float:
            Sumpelstiltskin.append(EbfBaseCalc[str(col)].sum())
        else:
            Sumpelstiltskin.append("IgnoreMePlz")
            
    data = [Sumpelstiltskin]
     
    EbfCalcSums = pd.DataFrame(data,columns=EbfBaseCalc.columns)

    EbfBaseCalc.to_csv(SaveFolderPath+r"\IsbeEbfCalc_550Naa"+str(FY)+".csv")
    
    EbfCalcSums.to_csv(SaveFolderPath+r"\IsbeEbfCalcComparisonsFY"+str(FY)+".csv")
    TierData.to_csv(SaveFolderPath+r"\IsbeEbfCalcTierComparisonsFY"+str(FY)+".csv")

