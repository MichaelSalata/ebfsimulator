# -*- coding: utf-8 -*-
"""
Created on Fri Oct  6 16:00:36 2023

@author: Christopher Poulos

EBF Base Calculation Script

"""
import os
import pandas as pd
import numpy as np
from scipy.optimize import minimize_scalar

#from mpmath import mp

# Set the precision to float128 (128 bits)
# mp.dps = 128

from decimal import Decimal

#total = Decimal(0)
#for _ in range(9):
#    total += Decimal('1') / Decimal('9')

#print(total)
#pd.options.display.float_format = '{:.100f}'.format

## ISSUE WITH CSV - DIST IDs are in scientific notation causes problem with merge. Changed this manually before
##                  by copy and pasting form the EBF calc. But when I edited the CSV to try and round correctly
##                  and saved it reverted.

## ISSUE WITH CSV - DIST IDs are in scientific notation causes problem with merge. Changed this manually before
##                  by copy and pasting form the EBF calc. But when I edited the CSV to try and round correctly
##                  and saved it reverted.

FolderPath = r"C:\Users\New Hire\Documents\GitHub\ebfsimulator\Data\RawData\EBFCalcWorkbooks"
Files = os.listdir(FolderPath)

EbfBaseCalc = pd.read_csv(FolderPath+"\Tier1RatioTier2Ratio.csv") # To test, I am using the ISBE official EBF calculations
LocalCapCapped = pd.read_csv(FolderPath+"\LocalCapRatioCapped.csv") # The EBF allocation requires this

EbfBaseCalc = pd.merge(EbfBaseCalc, LocalCapCapped, left_on='District ID', right_on='District ID')

Fat = 'Final Adequacy Target\n(Adjusted for Regionalization Factor)'
Afl = 'Final Adequacy Level '
Fir =  'Final Resources'
Lcp = 'Local Capacity Percentage\r\n(LCP)\r\nCapped at 90%'

EbfBaseCalc["FinalAdequacyTarget"] = EbfBaseCalc[Fat]
EbfBaseCalc["FinalAdequacyLevel"] = EbfBaseCalc[Afl]
EbfBaseCalc["FinalResources"] = EbfBaseCalc[Fir]
EbfBaseCalc["LocalCapacityPercentageCapped"] = EbfBaseCalc[Lcp]

# EbfBaseCalc["FinalAdequacyTarget"] = EbfBaseCalc[Fat].apply(lambda x: mp.mpf(str(x)))
# EbfBaseCalc["FinalAdequacyLevel"] = EbfBaseCalc[Afl].apply(lambda x: mp.mpf(str(x)))
# EbfBaseCalc["FinalResources"] = EbfBaseCalc[Fir].apply(lambda x: mp.mpf(str(x)))
# EbfBaseCalc["LocalCapacityPercentageCapped"] = EbfBaseCalc[Lcp].apply(lambda x: mp.mpf(str(x)))



# EbfBaseCalc["FinalAdequacyTarget"] = EbfBaseCalc["FinalAdequacyTarget"].astype('float128')
# EbfBaseCalc["FinalAdequacyLevel"] = EbfBaseCalc["FinalAdequacyLevel"].astype('float128')

# EbfBaseCalc["FinalResources"] = EbfBaseCalc["FinalResources"].astype('float128')



# Define the 'gap' function
def Gap(y):
    EbfBaseCalc['T1CutOff'] = np.where(EbfBaseCalc[Afl] < y, (y * EbfBaseCalc[Fat]) - EbfBaseCalc[Fir], 0)
    return EbfBaseCalc['T1CutOff'].sum()

# New Annual Appropriation - This will shape tier funding.

Naa = 300000000 # Set at the Minumum Funding Level ($350,000,000), $50 million goes to the Property Tax Relief Grant.

# Tier 1 new annual appropriations

T1Naa = Naa * 0.5

# Tier 1 Funding Gap
T1FG = T1Naa / 0.3

# Define the 'targetratio' function

def TargetRatio(x):
    return np.abs(Gap(x) - T1FG)


# Find the optimal cutoff using optimization


lb = 0
ub = 1

optimalCutOff = minimize_scalar(TargetRatio, bounds=(lb, ub), tol=0)


#optimalCutOff = minimize_scalar(TargetRatio, bounds=(0, 1),method='bounded')
# EBF official 2023 T1TR 73.1817144661339%
# method = bounded 1.1733699500693362e-05
# method = tol = tol=1e-10000000000000000000000000 1.283475056790273e-05
# method = tol = 0 1.283475056790273e-05

# Tier 1 Target Ratio 
T1TR = Decimal(optimalCutOff.x) # Got run time error but result was pretty accurate (see below) "RuntimeWarning: Method 'bounded' does not support relative tolerance in x; defaulting to absolute tolerance. warn("Method 'bounded' does not support relative tolerance in x; "

T1TR1 = float(T1TR)

IsbeT1TR = 73.1817144661339/100
T1TRAccuracy = T1TR-IsbeT1TR


a = round(T1TR,14)

#0.7318171500295462
#0.73817144661339
#0.73181715002955

T1TRAccuracyRounded = a-IsbeT1TR

TITR = a

# 73.18299794119069
# 73.1817144661339


# Use the target ratio to assign tiers and calculate tier2 funding gap

EbfBaseCalc['Tiers'] = np.select(
    [
        EbfBaseCalc[Afl] < T1TR,
        (EbfBaseCalc[Afl] >= T1TR) & (EbfBaseCalc[Afl] < 0.9),
        (EbfBaseCalc[Afl] >= 0.9) & (EbfBaseCalc[Afl] < 1),
        EbfBaseCalc[Afl] >= 1,
    ],
    [1.00, 2.00, 3.00, 4.00],
    default=0,
)


#EbfBaseCalc['Tiers'] = pd.to_numeric(EbfBaseCalc['Tiers'], errors='coerce') # attempting to solve TypeError: unsupported operand type(s) for -: 'int' and 'str' when I run the tier 2 funding gap code



EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR * EbfBaseCalc["FinalAdequacyTarget"]) - EbfBaseCalc["FinalResources"]).astype(float).round(2), np.nan)
#EbfBaseCalc['Tier1FundingGap'] = EbfBaseCalc['Tier1FundingGap'].astype(float).round(2)

EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'] * 0.3, np.nan)
#EbfBaseCalc['Tier1Funding'] = EbfBaseCalc['Tier1Funding'].round(2)

EbfBaseCalc['Tier2FundingGap'] = np.where(EbfBaseCalc['Tiers'] < 3, (0.9 * EbfBaseCalc[Fat]) - EbfBaseCalc[Fir] - EbfBaseCalc["Tier1Funding"] - (1 - EbfBaseCalc[Lcp]), np.nan)

EbfBaseCalc['Tier1FundingGap'] = np.where(EbfBaseCalc['Tiers'] == 1, ((T1TR * EbfBaseCalc["FinalAdequacyTarget"]) - EbfBaseCalc["FinalResources"]).astype(float).round(2), 0)
#EbfBaseCalc['Tier1FundingGap'] = EbfBaseCalc['Tier1FundingGap'].astype(float).round(2)

EbfBaseCalc['Tier1Funding'] = np.where(EbfBaseCalc['Tiers'] == 1, EbfBaseCalc['Tier1FundingGap'] * 0.3, 0)
#EbfBaseCalc['Tier1Funding'] = EbfBaseCalc['Tier1Funding'].round(2)

EbfBaseCalc['Tier2FundingGap'] = np.where(EbfBaseCalc['Tiers'] < 3, (0.9 * EbfBaseCalc[Fat]) - EbfBaseCalc[Fir] - EbfBaseCalc["Tier1Funding"] - (1 - EbfBaseCalc[Lcp]), 0)

#EbfBaseCalc['Tier2FundingGap'] = EbfBaseCalc['Tier2FundingGap'].round(2)

# Calculate tier 2 allocation rate (Tier 2 Allocation Rate is the only undefined rate, it depends on how New Annual Appropriations affect tiering)


# Tier 2 Funding is definied in the legislation

T2Funding = Naa * 0.49

# Total Tier 2 funding gap

T2FGSum = EbfBaseCalc['Tier2FundingGap'].sum()

# Tier 2 Allocation Rate

T2AR = T2Funding / T2FGSum

IsbeT2AR = 6.28315988096113/100
ARAccuracy = T2AR - IsbeT2AR

# Accuracy ratio off negative 2%. T2 funding gap over by 1.2 billion
# UPDATE - when I aded np.nan instead of 0 in Tier1FundingGap, Tier1Funding, and Tier2FundingGap variables accuraccy improved
# AR = is off by 0.008814252091760177 and sum is off by 287,828,401.8499999

# EBF official T2 funding gap = 2339587131.08 

print(2339587131.08 -T2FGSum)



