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

TO ADD ###########################################################

An overview of steps for Micaelan + Data needed (+sheets)

Step 1. Final Adequacy Gap
    
##############################################################################
##############################################################################

"""

import pandas as pd
import numpy as np
from scipy.optimize import minimize_scalar
    
# Set paths

FileFolderPath = r"C:\Users\New Hire\Documents\GitHub2\ebfsimulator\Data\RawData\EBFCalcWorkbooks"
SaveFolderPath = r"C:\Users\New Hire\Documents\GitHub2\ebfsimulator\Information"

# Looping through the years (YY)

for FY in [23,24]:

    # Joining Base Calc variables with Local Capity Target
    
    EbfBaseCalc = pd.read_excel(FileFolderPath+r"\IsbeEbfBaseCalcFY"+str(FY)+".xlsx")
    LocalCapCapped = pd.read_csv(FileFolderPath+r"\IsbeEbfLocalCapRatioCappedFY"+str(FY)+".csv")
    
    EbfBaseCalc = pd.merge(EbfBaseCalc, LocalCapCapped, left_on='District ID', right_on='District ID')
    
    # Cleaning and renaming the variables (keeping the original variables "Orig")
    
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
                'OrigGrossBaseFundingMinimumFY'+str(FY-1)]
    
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
        
    EbfBaseCalc["FinalAdequacyLevel"] = EbfBaseCalc[Fal].round(15) # Fal is rounding to fewer decimal places than the EBF official calc. However this isn't affecting the tiering (see below).
        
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
    
    
    #*****************************
    # Set New Annual Appropriation
    #*****************************
    
    Naa = 300000000 # Set at the Minumum Funding Level ($350,000,000), $50 million goes to the Property Tax Relief Grant the rest goes to the EBF grant.

    #Naa = 4850388661.11/(2027-2024) # Set at the current Adequacy Funding Gap (Sum of Positive Funding gaps) divided by 3 (years to 2027 target year)

    # PROBLEM: When set at a large enough NAA, Tiers 2 and Tier 3 are 0 which
    #           causes a Value error when compiling the tier statistics.

    # SOLUTION: Add a loop that adds missing tiers.

    #**************************************
    # Set new annual appropriations by tier
    #**************************************
    
    T1Naa = Naa * 0.5
    T2Naa = Naa * 0.49
    T3Naa = Naa * 0.009
    T3Naa = Naa * 0.001
    
    # Est. by State statute 105 ILCS 5/18-8.15(g)(1)
    
    #************************
    # Set tier 1 Funding Gap 
    #************************
    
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
    # the known tier 1 funding gap (Tier 1 new annual appropriation /0.3).
    
    # In theory, this should be 0. The summed tier 1 funding gaps should equal
    # the known tier 1 funding gap.
        
    # Define the 'gap' function
    
    def Gap(y):
        EbfBaseCalc['T1CutOff'] = np.where(EbfBaseCalc[Fal].astype(float).round(15) < y, (y * EbfBaseCalc[Fat].astype(float).round(2)) - EbfBaseCalc[Fir].astype(float).round(2), 0)
        return EbfBaseCalc['T1CutOff'].sum()
    
    # Define the 'targetratio' function
    
    def TargetRatio(x):
        return np.abs(Gap(x) - T1FG)
    
    optimalCutOff = minimize_scalar(TargetRatio, bounds=(0, 1), tol=0) # With Fal rounding set to 15. The tol = sets a high level of precision (not 100% sure how this works). Getting RuntimeWarning: Method 'bounded' does not support relative tolerance in x; defaulting to absolute tolerance. warn("Method 'bounded' does not support relative tolerance in x; "
    
    # Tier 1 Target Ratio 
    
    T1TR = optimalCutOff.x 

    #*********************
    # Assigning tiers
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


    #############################################################
    #############################################################
    #
    #   STEP 3: SOLVE THE MISSING TIER 2 ALLOCATION RATE PROBLEM 
    #
    #############################################################
    #############################################################

    # Note
    
    # golden rounding
    EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR.astype(float).round(10) * EbfBaseCalc["FinalAdequacyTarget"].astype(float).round(2)) - EbfBaseCalc["FinalResources"].astype(float).round(2)).astype(float).round(2), 0).astype(float).round(2)
    print("check 275")
    # low rounding
    #EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR.astype(float).round(2) * EbfBaseCalc["FinalAdequacyTarget"].astype(float).round(2)) - EbfBaseCalc["FinalResources"].astype(float).round(2)).astype(float).round(2), np.nan).astype(float).round(2)
    
    # max rounding
    #EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR.astype(float).round(10) * EbfBaseCalc["FinalAdequacyTarget"].astype(float).round(64)) - EbfBaseCalc["FinalResources"].astype(float).round(64)).astype(float).round(64), 0).astype(float).round(64)
    
    T1FGSum = EbfBaseCalc['Tier1FundingGap'].sum()
    IsbeT1FGSum =  500000000.00 
    T1FGDiff = T1FGSum - IsbeT1FGSum
    #At T1TR rounded to 10 : 53.919999957084656. The gap is is very large (~18 million) at 2 decimals and shrinks until 10, then increases by about 30 cents
    #Same results when the where clause ends with 0 and np.nan.
    
    # golden rounding
    EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'].astype(float).round(10) * 0.3, 0).astype(float).round(64)
    #min rounding
    #EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'].astype(float).round(2) * 0.3, np.nan).astype(float).round(2)
    # max rounding
    #EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'].astype(float).round(64) * 0.3, np.nan).astype(float).round(64)
    
    EbfBaseCalc["Tier1PerPupilFinal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier1Funding"]/EbfBaseCalc["OrigTotalAse"],0)
    
    Tier1PerPupilMax = EbfBaseCalc["Tier1PerPupilFinal"].max()
    
    T1FSum = EbfBaseCalc['Tier1Funding'].sum()
    IsbeT1FSum = 150000000.00 
     
    T1FDiff = T1FSum - IsbeT1FSum
    #16.175999999046326
    
    # golden rounding
    EbfBaseCalc['Tier2FundingGap'] = np.where((EbfBaseCalc['Tiers'] < 3), ((0.9 * EbfBaseCalc[Fat].astype(float).round(64)) - EbfBaseCalc[Fir].astype(float).round(64) - EbfBaseCalc["Tier1Funding"].astype(float).round(64)) * (1 - EbfBaseCalc[Lcp].astype(float).round(64)), 0).astype(float).round(64)
    
    T1FSum = EbfBaseCalc['Tier1Funding'].sum()
    IsbeT1FSum = 150000000.00 
     
    T1FDiff = T1FSum - IsbeT1FSum
    #16.175999999046326
    
    #EbfBaseCalc['Tier2FundingGap'] = EbfBaseCalc['Tier2FundingGap'].round(2)
    
    # Calculate tier 2 allocation rate (Tier 2 Allocation Rate is the only undefined rate, it depends on how New Annual Appropriations affect tiering)
    
    
    # Tier 2 Funding is definied in the legislation
    
    T2Funding = Naa * 0.49
    
    # Total Tier 2 funding gap
    
    T2FG = EbfBaseCalc['Tier2FundingGap'].sum()
    
    # Tier 2 Allocation Rate
    
    T2AR = T2Funding / T2FG
    
    IsbeT2AR = 6.28315988096113/100
    ARAccuracy = T2AR - IsbeT2AR
    
    # Accuracy is very precise now -- this is after increasing rounding above (10 for funding gap and 64 for overall t1 funding)
    # in the EBF Tier1Funding and Funding gap variable, changing np.nans to 0s, and changing the
    # FAT rounding to 100 EbfBaseCalc["FinalAdequacyTarget"] = EbfBaseCalc[Fat].round(100).
    # Current versus EBF official 
    # 0.06273365880206214
    # 0.0628315988096113
    # Difference: -9.794000754916043e-05
    
    # Further note: I changed the Fat rounding to 2 decimals. Results.
    # In addition when I changed the tier 1 funding and funding gap all to 2 decimals
    # the result is 0.06262569298230516 a larger difference -0.0002059058273061326
    # when I change the 0's in the where clause to np.nan the result is
    # 0.09709171999369871 a difference of 0.034260121184087416.
    
    # Further note: When I round to 10 across the board in Tier2FundingGap
    # accuracy improves. Difference is 3.1898285401954496e-10
    
    # new T2AR = 0.06283159912859415
    
    IsbeT2FG =  2339587131.08 
    
    T2FGDiff = T2FG - IsbeT2FG
    
    # The tier 2 funding gap is 2339587119.200051, this is an -11.87994909286499 difference from the official
    # When I increase rounding to 64 nothing changes.
    
    # When I increase all decimals to 64 the gap grows considerably....(#max rounding) 
    # I am using #golden rounding which produces smallest T2 gap
    
    # When I add my T2AR and T1TR to the EBF calc
    
    IsbeT2FGRevised = 2339587119.14858
    T2FGDiffRevised = T2FG - IsbeT2FGRevised
    
    # Difference is 0.05147075653076172
    
    
    # Prior to the changes above in decimals places:
    
    # Accuracy ratio off negative 2%. T2 funding gap over by 1.2 billion
    # UPDATE - when I aded np.nan instead of 0 in Tier1FundingGap, Tier1Funding, and Tier2FundingGap variables accuraccy improved
    # AR = is off by 0.008814252091760177 and sum is off by 287,828,401.8499999
    # EBF official T2 funding gap = 2339587131.08 
    
    #print(2339587131.08 -T2FGSum)
    
    #EbfBaseCalc["Tier1TestFG"] = EbfBaseCalc["OrigTier1FundingGap"] - EbfBaseCalc["Tier1FundingGap"]
    #EbfBaseCalc["Tier1TestF"] = EbfBaseCalc["OrigTier1Funding"] - EbfBaseCalc["Tier1Funding"]
    #EbfBaseCalc["Tier2TestFG"] = EbfBaseCalc["OrigTier2FundingGap"] - EbfBaseCalc["Tier2FundingGap"]
    
    #CheckMe = EbfBaseCalc[["OrigTier1FundingGap","Tier1FundingGap","OrigTier1Funding","Tier1Funding","Tier1TestFG","Tier1TestF"]]
    
    #FGAccuracy = EbfBaseCalc["Tier1TestFG"].sum()
    #FG2Accuracy = EbfBaseCalc["Tier2TestFG"].sum()
    #FAccuracy = EbfBaseCalc["Tier1TestF"].sum()
    
    SumT2FGo = EbfBaseCalc["OrigTier2FundingGap"].sum()
    SumT2FG = EbfBaseCalc["Tier2FundingGap"].sum()
    
    # Creating allocation rates for tier 2, 3, and 4 for next set of calculations
    
    T3FG = EbfBaseCalc.loc[EbfBaseCalc["Tiers"] == 3,"OrigFinalAdequacyTargetAdjustedForRegionalizationFactor"].sum().astype(float).round(2)
    T3AR = T3Naa / T3FG
    
    T4FG = EbfBaseCalc.loc[EbfBaseCalc["Tiers"] == 4,"OrigFinalAdequacyTargetAdjustedForRegionalizationFactor"].sum().astype(float).round(2)
    T4AR = T3Naa / T4FG
    
    
    # Tier 3 funding
       
    EbfBaseCalc["Tier3Funding"] = np.where(EbfBaseCalc["Tiers"]==3,EbfBaseCalc["FinalAdequacyTarget"]*T3AR.astype(float).round(64),0).astype(float).round(64)
    
    EbfBaseCalc["Tier3PerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["Tier3Funding"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)
    
    Tier3PerPupilMax = EbfBaseCalc["Tier3PerPupil"].max()
    
    # Tier 4 funding
    
    EbfBaseCalc["Tier4Funding"] = np.where(EbfBaseCalc["Tiers"]==4,EbfBaseCalc["FinalAdequacyTarget"]*T4AR.astype(float).round(64),0).astype(float).round(2)
    EbfBaseCalc["Tier4PerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["Tier4Funding"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)
    
    Tier4PerPupilMax = EbfBaseCalc["Tier4PerPupil"].max()
    
    #EbfBaseCalc["Tier4PerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["Tier4Funding"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)
         
    # Tier 2 funding
         
    #   Step 1
    
    EbfBaseCalc["Tier2FundingStep1"] = np.where(EbfBaseCalc["Tiers"] < 3, EbfBaseCalc["Tier2FundingGap"]*T2AR.astype(float).round(64),0).astype(float).round(64)
         
    EbfBaseCalc["Tier2PerPupilOriginal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep1"]/EbfBaseCalc["OrigTotalAse"],0).astype(float).round(2)     
    
    #   Step 2
    
    EbfBaseCalc["Tier2FundingStep2"] = np.where((EbfBaseCalc["Tiers"] == 2) & (EbfBaseCalc["Tier2PerPupilOriginal"]<Tier3PerPupilMax),Tier3PerPupilMax*EbfBaseCalc["OrigTotalAse"],EbfBaseCalc["Tier2FundingStep1"]).astype(float).round(64)
         
    T2FS1Sum = EbfBaseCalc["Tier2FundingStep1"].sum()
    T2FS2Sum = EbfBaseCalc["Tier2FundingStep2"].sum()
    
    Tier2FundingStep2Revised = EbfBaseCalc["Tier2FundingStep1"].sum().astype(float).round(10)/EbfBaseCalc["Tier2FundingStep2"].sum().astype(float).round(10)
    
    # Step 3
         
    EbfBaseCalc["Tier2FundingStep3"] = EbfBaseCalc["Tier2FundingStep2"]*Tier2FundingStep2Revised
    
    T2FS3Sum = EbfBaseCalc["Tier2FundingStep3"].sum()
       
    # Final Tier 2 Per Student
       
    EbfBaseCalc["Tier2PerPupilFinal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep3"]/EbfBaseCalc["OrigTotalAse"],0)
    
    Tier2PerPupilFinalMax = EbfBaseCalc["Tier2PerPupilFinal"].max()
    
    EbfBaseCalc["Tier2PerPupilOriginal"] = np.where(EbfBaseCalc["OrigTotalAse"]>0,EbfBaseCalc["Tier2FundingStep1"]/EbfBaseCalc["OrigTotalAse"],0)
    
    Tier2PerPupilOrigMax = EbfBaseCalc["Tier2PerPupilFinal"].max()
         
    # Calculating total state contribution
          
    # Calculated new FY Funding
    
    EbfBaseCalc["NewFYTierFunding"] = np.floor((EbfBaseCalc["Tier1Funding"] + EbfBaseCalc["Tier2FundingStep3"] + EbfBaseCalc["Tier3Funding"] + EbfBaseCalc["Tier4Funding"])*100)/100
    
    NewFundingSum = EbfBaseCalc["NewFYTierFunding"].sum()
    
    # Calculated new FY Funding (per pupil)
    
    EbfBaseCalc["NewFYFundingPerPupil"] = np.where(EbfBaseCalc["OrigTotalAse"] > 0, EbfBaseCalc["NewFYTierFunding"]/EbfBaseCalc["OrigTotalAse"],0).round(64)
         
    # Total gross state FY contribution
    
    EbfBaseCalc["GrossFYFunding"] = EbfBaseCalc["NewFYTierFunding"] + EbfBaseCalc["OrigGrossBaseFundingMinimumFY"+str(FY-1)]
         
    GrossFYFundingSum = EbfBaseCalc["GrossFYFunding"].sum()
    
    EbfBaseCalc["SumOfPositiveFundingGaps"] = np.where(EbfBaseCalc["OrigAdequacyFundingGap"] > 0,EbfBaseCalc["OrigAdequacyFundingGap"],0)
    print("check 471")
    AnalysisMode = []
    for col in EbfBaseCalc.columns:
        if EbfBaseCalc[str(col)].dtypes == float:
            AnalysisMode.append(EbfBaseCalc[str(col)].sum())
        else:
            AnalysisMode.append("IgnoreMePlz")
    print("check 478")
    data = [AnalysisMode]
    df = pd.DataFrame(data,columns=EbfBaseCalc.columns)
    
    # PROBLEM: When the NAA changes the tiering changes. When NAA is great enough
    #           There are no tier 2 districts. There will only ever be the problem
    #           of no Tier 1, 2, or 3 districts. If tier X doesn't exist then
    #           the count is 0.
    
    Tiers = EbfBaseCalc["Tiers"].value_counts()
    Tiers = pd.DataFrame(Tiers)
    
    Tiers = Tiers.sort_values('Tiers')
    print("check 285")
    PerPupil = [Tier1PerPupilMax,Tier2PerPupilFinalMax,Tier3PerPupilMax,Tier4PerPupilMax]
    TargetRatios = [T1TR,None,None,None]
    AllocationRates = [.3,T2AR,T3AR,T4AR]
    print("check 489")
    data = {
          "Tiers" : [1,2,3,4],
          "TierCount" : Tiers["count"],
          "PerPupil" : PerPupil,
          "TargetRatios" : TargetRatios,
          "AllocationRates" : AllocationRates}
    print("check 496")
    TierData = pd.DataFrame(data)
    
    df.to_csv(SavePath+r"\IsbeEbfCalcComparisonsFY"+str(FY)+".csv")
    print("check 500")
    TierData.to_csv(SavePath+r"\IsbeEbfCalcTierComparisonsFY"+str(FY)+".csv")
    print("check 502")
#    Chicago = EbfBaseCalc[EbfBaseCalc["OrigDistrictID"] == "d1501629902500"]
#    print(Chicago["NewFYTierFunding"])
