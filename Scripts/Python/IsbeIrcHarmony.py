# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import pandas as pd
import os

# Creating IRC variable list for Manuel

savepath = r"C:\Users\New Hire\Documents\GitHub\ebfsimulator\Data\CleanData"
path = r"C:\Users\New Hire\Documents\GitHub\ebfsimulator\Data\RawData\ISBEReportCard"

IsbeIrc22Gen = pd.read_excel(path+"\ISBE_IRC_22.xlsx",sheet_name="General")
IsbeIrc22Fin = pd.read_excel(path+"\ISBE_IRC_22.xlsx",sheet_name="Finance")

GenVars = IsbeIrc22Gen.columns
AllVars = GenVars.append(IsbeIrc22Fin.columns)


# Selected variables - short list 60
SelectedVarsShortList = [AllVars[i] for i in list(range(0,9)) + list(range(15,27)) + list(range(1286,1326))] 
dataShort = ({"SelectedVariablesShortList" : SelectedVarsShortList})
dfShort = pd.DataFrame(dataShort)
dfShort['SheetNameShort'] = None
dfShort.loc[0:20, 'SheetNameShort'] = 'General'
dfShort.loc[21:60, 'SheetNameShort'] = 'Finance'


# Selected variables - long list 102
SelectedVarsLongList = [AllVars[i] for i in list(range(0,9)) + list(range(15,27)) + list(range(47,78)) + list(range(1276,1326))] 
dataLong = ({"SelectedVariablesLongList" : SelectedVarsLongList})
dfLong = pd.DataFrame(dataLong)
dfLong['SheetNameLong'] = None
dfLong.loc[0:51, 'SheetNameLong'] = 'General'
dfLong.loc[52:101, 'SheetNameLong'] = 'Finance'

dfLong.to_csv(savepath+"\IsbeReportCardVars\ShortListSelectedVariablesForManuel.csv")
dfShort.to_csv(savepath+"\IsbeReportCardVars\LongListSelectedVariablesForManuel.csv")


## Code Used to create comparisons of variables across years found in C:\Users\New Hire\Documents\GitHub\ebfsimulator\Data\CleanData\IsbeReportCardVars\ISBE_IRC_{LaterYear}_and_{EarlierYear}

fileList = [x for x in os.listdir(path) if x.startswith("ISBE")]

for file in fileList:
    filePath = path+file
    print(filePath)    
    name,ext = os.path.splitext(file)
    print(name)
    a,b,year = name.split("_")
    year2 = str((int(year)-1))
    print(year,year2)
    try:
        df_year2 = pd.read_excel(path+"\ISBE_IRC_"+year2+".xlsx",sheet_name="General")
        df_year = pd.read_excel(path+"\ISBE_IRC_"+year+".xlsx",sheet_name="General")
        
        
        ircyear2 = df_year2.columns.tolist()
        ircyear = df_year.columns.tolist()

        if ircyear2 != ircyear:
            diffy2y1 = np.setdiff1d(ircyear2,ircyear).tolist()
            diffy1y2 = np.setdiff1d(ircyear,ircyear2).tolist()
            
        IrcY2Y1Match = [x for x in ircyear2 if x not in diffy2y1]
        IrcY1Y2Match = [x for x in ircyear if x not in diffy1y2]
        
        maxLen = max(len(diffy2y1), len(diffy1y2), len(IrcY2Y1Match), len(IrcY1Y2Match))
        
        diffy2y1 += [np.nan] * (maxLen - len(diffy2y1))
        diffy1y2 += [np.nan] * (maxLen - len(diffy1y2))
        IrcY2Y1Match += [np.nan] * (maxLen - len(IrcY2Y1Match))
        IrcY1Y2Match += [np.nan] * (maxLen - len(IrcY1Y2Match))

        IrcY2Y1Match.sort()
        IrcY1Y2Match.sort()
        
        df = pd.DataFrame({'ISBE_IRC_'+year2+'_in_IRC_'+year: IrcY2Y1Match,'ISBE_IRC_'+year+'_in_IRC_'+year2: IrcY1Y2Match,'ISBE_IRC_'+year2+'_not_in_IRC_'+year: diffy2y1, 'ISBE_IRC_'+year+'_not_in_IRC_'+year2: diffy1y2})

        df.to_csv(savepath+"\\IsbeReportCardVars\\ISBE_IRC_"+str(year)+"_and_"+str(year2)+".csv")
        
        print("""
              ⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⡀⣀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀ ⠀⢀⣀⣀⡀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣴⠶⠿⠛⠛⠛⠛⠛⠛⠛⠿⠷⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀ ⣠⡾⠟⠛⠛⠛⠿⣦⣄⠀⣠⣴⠿⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⢷⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀ ⣼⡟⠀⠀⠀⠀⠀⠀⠈⢙⡿⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠙⢿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
 ⢰⣿⠀⠀⠀⠀⠀⠀⠀⠀⠉⠀⠀⠀⠀⠀⠀⠀⠀⣀⡀⠀⠀⠀⠀⠀⠀⣀⡀⠀⠀⠀⠀⠀⠀⠀⠙⢿⣦⠀⠀⠀⠀⠀⠀⠀⠀
⢸⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⡎⠉⢱⡀⠀⠀⠀⠀⡜⠁⠹⡄⠀⠀⠀⠀⠀⠀⠀⠀⠹⣷⡀⠀⠀   Hey there, fyi I just finished  ⠀⠀⠀⠀
⠈⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⢸⡇⠀⠀⠀⢰⡇⠀⢠⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣷⡀⠀⠀⠀SY 20"""+year+""" and SY 20"""+year2+"""!!
⠀⢹⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣶⣿⡇⠀⠀⠀⢸⣿⣶⣾⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣧⠀⠀⠀⠀⠀
⠀⠀⢻⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⡇⠀⠀⠀⠸⣿⣿⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣆⠀⠀⠀⠀
⠀⠀⠀⠹⣷⡴⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⣿⠁⠀⠀⠀⠀⢿⣿⣿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣷⡀⠀⠀
⠀⠀⠀⠀⢸⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠁⢠⣶⣶⣶⣦⠈⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣷⡀⠀
⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣏⠀⢈⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⢹⣇⠀
⠀⠀⠀⠀⠘⣿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀
⠀⠀⠀⠀⠀⢹⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡟⠀
⠀⠀⠀⠀⠀⠀⢿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣄⠀⠀⠀⣀⣴⡿⠁⠀
⠀⠀⠀⠀⠀⠀⣸⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣨⣿⣿⡛⠛⠉⠀⠀⠀
⠀⠀⠀⢀⣴⣿⠋⠁⠙⢧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⠏⠈⠙⠻⣶⣄⠀⠀⠀
⠀⢀⣴⣿⣯⣴⡆⠀⠀⠀⠙⢦⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣴⠟⠁⠀ ⢰⣶⣬⣻⣷⡀⠀
⠀⣾⠏⢸⣿⠿⠃⠀⠀⠀⠀⠀⠙⠳⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⠶⠋⠀⠀⠀⠀ ⠈⠻⢿⡿⠹⣿⡀
⢸⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠲⢦⣤⣤⣀⣀⠀⢀⣀⣠⣤⣤⠶⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⠀⣹⡇
⠀⠻⣷⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣠⣬⣿⠟⠛⠻⣿⣯⣥⣀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀ ⣀⣠⣴⡿⠃
⠀⠀⠉⠛⠛⠿⠿⠶⠶⠶⠶⠶⠿⠿⠿⠟⠛⠛⠋⠉⠀⠀⠀⠀⠀⠉⠉⠛⠛⠻⠿⠿⠿⠶⠶⠶⠶⠶⠾⠿⠛⠛⠋""")
        
    except FileNotFoundError:
        print(file+" not Found")



"""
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
"""