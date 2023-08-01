# -*- coding: utf-8 -*-
"""
Author: Chris

Note: copy and pasted from Python console, edit this.
"""
import pandas as pd
import plotly.graph_objects as go


afr = pd.read_csv("C:/Users/cdpou/Documents/GitHub/ebfsimulator/CleanData/AFRs/0unrestrictedstateaid_by_fund_2022_clean.csv")

afr2 = afr.fillna(0)

afr3 = afr[afr['fundnum']==0]

afr3 = afr3[afr3['distnum']!="56-099-2020"]

afr4 = afr3[afr3['fundnum']==0]

afr4.info()
"""

Index: 848 entries, 0 to 3396
Data columns (total 16 columns):
 #   Column    Non-Null Count  Dtype  
---  ------    --------------  -----  
 0   fundnum   848 non-null    int64  
 1   acctnum   848 non-null    int64  
 2   acctnam   848 non-null    object 
 3   edufund   848 non-null    float64
 4   opmfund   848 non-null    float64
 5   dbtfund   848 non-null    float64
 6   tpofund   848 non-null    float64
 7   rtrfund   848 non-null    float64
 8   capfund   848 non-null    float64
 9   wkcfund   848 non-null    float64
 10  trtfund   848 non-null    float64
 11  sfyfund   848 non-null    float64
 12  totfund   848 non-null    float64
 13  year      848 non-null    int64  
 14  distnum   848 non-null    object 
 15  distname  848 non-null    object 
dtypes: float64(10), int64(3), object(3)
memory usage: 112.6+ KB

"""

columns_to_sum = afr4.loc[:,'edufund':'sfyfund']

sum_result = columns_to_sum.sum(axis=1)

afr4['totfund'] = sum_result

iltotaldbt_sum = afr4['dbtfund'].sum()
iltotaltot_sum = afr4['totfund'].sum()
iltotalopm_sum = afr4['opmfund'].sum()
iltotaledu_sum = afr4['edufund'].sum()

iltotal_per = {
    "dbt_per" : iltotaldbt_sum/iltotaltot_sum,
    "edu_per" : iltotaledu_sum/iltotaltot_sum,
    "opm_per" : iltotalopm_sum/iltotaltot_sum
    }

df= pd.DataFrame(iltotal_per,index=[0])

