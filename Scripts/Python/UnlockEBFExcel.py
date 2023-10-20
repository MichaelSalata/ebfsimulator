# -*- coding: utf-8 -*-
"""
Created on Mon Sep 25 09:58:42 2023

@author: Micaelan Valesky
"""
# INSTRUCTIONS
# to remove sheet protection from an excel workbook's sheets, use a zip
# software (like 7zip) to extract the excel file to a folder (right click,
# 'Extract...'). Open the folder -> xl -> worksheets. Copy this directory path,
# and replace 'path' below with this directory. Then run this code. It will
# remove the sheetProtection xml. Once the code has run, re-zip the parent
# directory of the extracted excel workbook, and open the excel file.
# The excel sheets should no longer be protected; you should be able to edit cells.
import os
import xml.dom.minidom as mini

path = r"/Users/manuelmendez/Desktop/University of Chicago/4th Quarter/DSI Data Fellowship/ebfsimulator/Data/RawData/EBFCalcWorkbooks/FY20-EBF-Full-Calc-Revised_UNLOCKED_EDITING/xl/worksheets"

files = os.listdir(path)

for file in files:
    if "sheet" in file:
        text = mini.parse(f'{path}/{file}')
        
        nodes = text.getElementsByTagName('sheetProtection')
        for node in nodes:
            parent = node.parentNode
            parent.removeChild(node)
            
        nodes = text.getElementsByTagName('protectedRanges')
        for node in nodes:
            parent = node.parentNode
            parent.removeChild(node)
            
        with open(f'{path}\{file}', 'w') as fs:
            fs.write(text.toxml())
            fs.close()

