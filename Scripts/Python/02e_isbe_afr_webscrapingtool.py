# Illinois State Board of Education - Annual Financial Report Webscraper

# Function: Downloads all of the ISBE AFRs and creates a data set with evidence-based funding or general state aid spending by fund, district, and year

# Process:  1) Opens the AFR folder for each year, 
#           2) Creates list of the excel file names,
#           3) Downloads the files in the list, 
#           4) Cleans the files and creates a new dataset with EBF or (prior to EBF) GSA spending by fund, district, and year. 


import re
import numpy as np
import os
import pandas as pd
import xlrd
import requests
from bs4 import BeautifulSoup as bs
from playwright.sync_api import Playwright, sync_playwright, expect
from datetime import datetime
startTime = datetime.now()

def run(playwright: Playwright) -> None:

    # Navigate to AFR/FY

    browser = playwright.chromium.launch(headless=False,slow_mo=50)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://cerberus.isbe.net")
    page.fill('input#username','finread')
    page.click('button[type=submit]')
    page.goto("https://cerberus.isbe.net/file/d/AFR/")

    # Loop through each year: 
    
    for year in range(2018,2019):

        # Create a folder for the year and make it the path

        directory = "C:/Users/New Hire/Desktop/dl_test/"+str(year)

        os.mkdir(directory)

        page.goto("https://cerberus.isbe.net/file/d/AFR/"+str(year)+"/")

        # This line of coes uses the selector for the folders in the AFR/FY folder. 
        # They folder changes over time from "[Year] School Districts" to "School Districts"
        # but it is always the second selector.

        page.locator('a.fd').nth(1).click()

        # Find the last file using the 'a.f' selector

        endhere = page.locator('a.f').last.inner_text()
        print (endhere)

        # Create a list of district files by finding the Nth file using the selector above but stopping at the last file (otherwise a TimeOutError will occur)
        # To my knowledge there have never been more than ~860 districts. Setting the Nth limit at 1000 should find all the file names.

        district_list = []

        for x in range(0,1000):

            if str(page.locator('a.f').nth(x).inner_text())[2:] == str(endhere[2:]):
                break
            else:
                district_list.append(str(page.locator('a.f').nth(x).inner_text())[2:])

        district_list.append(endhere[2:])
        print(district_list)

        # Use the list above to download the files

        for file in district_list:
                with page.expect_download() as download_info:
                     page.get_by_role("link", name= file ).click()
                     download = download_info.value
                     download.save_as(directory+"/"+file)


        dir_list = os.listdir(directory)

        print(dir_list)

        rev_table = []
        # try:
        # except FileNotFoundError

        
        for file in dir_list:

            try:
                
                pre,ext = os.path.splitext(file)

                file_save = pre + str(ext).lower()
    
                xlsx = directory+"\\"+file
    
                tabs = pd.ExcelFile(directory+"\\"+file).sheet_names
    
                print(tabs)
    
                revsheetlist = []
    
                for l in list(tabs):
                
                    if(l.startswith("Rev")):
                        revsheet = str(l)
                        print(revsheet)
    
                        rev = pd.read_excel(xlsx, sheet_name = revsheet, header = [0,1])
                        rev.columns = rev.columns.map('_'.join)
                        rev.rename_axis('Description').reset_index()
                        rev.to_excel(directory+"/rev_"+file_save)
                        os.remove(directory+"/"+file)
                        df = pd.DataFrame(rev)

                        acctnum = []
                        acctnam = []
                        edufund = []
                        opmfund = []
                        dbtfund = []
                        tpofund = []
                        rtrfund = []
                        capfund = []
                        wkcfund = []
                        trtfund = []
                        sfyfund = []
                        totfund = []

                        for row in df.itertuples():

                            if row[2] >= 3001 and row[2] < 3100:
                                acctnum.append(row[2])
                                acctnam.append(row[1])
                                edufund.append(row[3])
                                opmfund.append(row[4])
                                dbtfund.append(row[5])
                                tpofund.append(row[6])
                                rtrfund.append(row[7])
                                capfund.append(row[8])
                                wkcfund.append(row[9])
                                trtfund.append(row[10])
                                sfyfund.append(row[11])
#                                totfund.append(sum(row[3:11]))

                        print(acctnum)
                        print(acctnam)
                        print(edufund)
                        print(opmfund)
                        print(dbtfund)
                        print(tpofund)
                        print(rtrfund)
                        print(capfund)
                        print(wkcfund)
                        print(trtfund)
                        print(sfyfund)
#                        print(totfund)

                        print(df.columns)

                        df_table = pd.DataFrame({'acctnum' : acctnum,
                                                 'acctnam' : acctnam,
                                                 'edufund' : edufund,
                                                 'opmfund' : opmfund,
                                                 'dbtfund' : dbtfund,
                                                 'tpofund' : tpofund,
                                                 'rtrfund' : rtrfund,
                                                 'capfund' : capfund,
                                                 'wkcfund' : wkcfund,
                                                 'trtfund' : trtfund,
                                                 'sfyfund' : sfyfund})
                        df_table.fillna(0, inplace=True)
                        df_table['totfund'] = df_table[['edufund', 'sfyfund', 'opmfund', 'dbtfund']].sum(axis=1)
                        df_table['year'] = int(year)
                        df_table['distnum'] = pre[:11]
                        print(pre[:11])
                        rcdts,name = pre.split(' ',1)
                        df_table['distname'] = name
                        print(name)

                        print(df_table)

                        rev_table.append(df_table)
                os.remove(directory+"/rev_"+file_save)
            except FileNotFoundError as e:
                print(e)
        final_rev_table = pd.concat(rev_table)
        print(final_rev_table)
        final_rev_table.to_excel(directory+"/0unrestrictedstateaid_by_fund_"+str(year)+".xlsx")
    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)

     
print(datetime.now() - startTime)