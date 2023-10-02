# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import pandas as pd
import os

# CREATE A REPORT CARD FOLDER TO ITEREARTE THROUGH
# path = RawData
# fileList = os.listdir(path)
# for file in fileList:
#  filePath = path+file
#    

filepath = r"C:\Users\New Hire\Documents\GitHub\ebfsimulator\RawData"
path = r"C:\\Users\\New Hire\\Documents\\GitHub\\ebfsimulator\\CleanData"

df1 = pd.read_excel(filepath+"\ISBE_IRC_19.xlsx",sheet_name="General")
df2 = pd.read_excel(filepath+"\ISBE_IRC_20.xlsx",sheet_name="General")

irc19 = df1.columns.tolist()
irc20 = df2.columns.tolist()

if irc19 != irc20:
    diff1920 = np.setdiff1d(irc19,irc20).tolist()
    diff2019 = np.setdiff1d(irc20,irc19).tolist()
    
Irc1920Match = [x for x in irc19 if x not in diff1920]
Irc2019Match = [x for x in irc20 if x not in diff2019]

    
maxLen = max(len(diff1920), len(diff2019), len(Irc1920Match), len(Irc2019Match))

# Pad the lists with NaN values to make them equal in length
diff1920 += [np.nan] * (maxLen - len(diff1920))
diff2019 += [np.nan] * (maxLen - len(diff2019))
Irc1920Match += [np.nan] * (maxLen - len(Irc1920Match))
Irc2019Match += [np.nan] * (maxLen - len(Irc2019Match))

Irc1920Match.sort()
Irc2019Match.sort()

# Create a DataFrame
df = pd.DataFrame({'ISBE_IRC_19_in_IRC_20': Irc1920Match,'ISBE_IRC_20_in_IRC_19': Irc2019Match,'ISBE_IRC_19_not_in_IRC_20': diff1920, 'ISBE_IRC_20_not_in_IRC_19': diff2019})

df.to_csv(path+"\\TestColumnCheck.csv")
