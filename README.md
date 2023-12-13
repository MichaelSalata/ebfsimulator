![](https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExMzV5NTN2eTFvczRiamkxdm14ZnN5bmJmOHB1NDJlYzFmbWkyY21zeCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/hFaB5Cjj8sVeYEtWjI/giphy.gif)

# Micaelan/Chris check-in meetings

### Notes to keep in mind/outstanding questions
- il_fy22_roe_li_data_raw has the ROE RCDT crosswalk (I believe ROEs are aggregates of districts)
- Figure out data structure for inputs
------------------------------------------
### Running list of things to discuss 
### <sup> (_we can delete if/when the list begins to extend until infinity_) <sup>
- Set up CPS data meeting
- Target dates for CPS EBF unlocked (school-level) & Illinois EBF unlocked (district-level).
- Chris to do: prior to DSI start date create a process for downloading and documenting data, figure out Micaelan's preferred process/workspace for coding purposes.
- MVG: determine file structure for data (maybe get rid of "EBFbasecalculationoutput" and "EBFCalculations" folders from the CleanData folder, as these have nothing in them
___________________________________________

### Miscellaneous things and stuff

**CPS' data**
| Dataset | Number of 'separate' datasets | Years | Notes |
|---------|-----------------|-------|-------|
|LEP,SPED,LI,IEP report| 14 | SY10-SY23| |
|Racial/ethnic survey | 24 | SY00-SY23|
|20th day membership report |18|SY06-SY23 |
|Cohort Graduation and Dropout Rates, 2020 Method| 1 |
|Cohort Dropout and Graduation Rates, 2015 Method | 1 |
|Cohort Dropout and Graduation Rates, Prior Method (1999-2014)| 1 |
|One Year Dropout Rates - Grades 9 - 12, 2015 Method| 1 |
|One Year Dropout Rates - Grades 9 - 12, Prior Method (1999-2014)| 1 |
|Early College and Career Credentials| 1 |
|Freshmen On-Track, 2015 Method| 1 |
|Freshmen On-Track, Prior Method (1997-2014)| 1 |
|Learn.Plan.Succeed.| 1 |
|Mobility Rates| 1 |
|Suspensions and Expulsions| 1 |
| Accountability reports | 9 | SY04-SY20 | School Progress Reports | "To view a School Progress Report,visit the "Downloads" tab on any school's profile page, accessible from cps.edu/findaschool"  | see note 4 |
| Assessment reports | 13 | 
|CPS School Profile API Documentation | 34 |
|CPS School Actions API Documentation | 4 | | 
|CPS Calendar API Documentation	| 3 |
|CPS District API Documentation	| 5 |
|CPS Health API Documentation	| 30 | | data on COVID and vaccination rates
|CPS LSC API Documentation	| 6 |
|CPS Facilities API Documentation | NA |
|CPS PRTO API Documentation | NA | | People trained in physical restraint and timeout. This one might require iterating through school ids |
| School location shapefile | 17  | SY07-SY23 
| School boundary shapefile | 17 | SY07-SY23
| Capital budgets | 28 | SY96-SY23
| Employee position files | 10 | SY13-SY22 | Filed quarterly 
| Total | 237 |

**ISBE's data**
SY1997-SY2022 - 

** Needed CPS data sets **

| Dataset | Years needed | Notes <sub>1|
|---------|-------|------|
| Limited English Proficiency, Special Ed, Low Income, IEP Report | SY11995-96 - SY2008-09 |
| Racial/ethnic reports | SY1995-96 SY1998-99 |
| 20th day membership report | SY1995-96 - SY2004-05 |
| 5-year capital improvement plans<br>/capital spending budgets | SY1995-96 - SY2022-2023 | These are presumably available in some accessible <br> data format - CPS has an interactive capital budget <br>page that draws on this info SY2014-present. Awhile back a CTU researcher <br> shared her capital data with me she had it going back to 1995-96, <br>so I imagine it's available. Alternatively PDFs. |
| Employee Position Files | SY/FY?1995 - 2013 | PDFS are available online 2009-2013, csv/excel files are downloadable after |
| Operations budgets | SY1995-96 - SY2014-15 | These are available to download SY2015-16 - present and on an interactive platfrom SY2013-14 to SY2014-15.  Alternatively PDFs. |
| School location shapefiles | SY1995-96 SY2006-07 | Alternatively addresses to geocode |
| Attendance boundary shapefiles | SY1995-96 SY2006-07 | Alternatively pdfs of the boundaries (I know using GIS we can georeference images) |
| RCDTS - School ID crosswalks | SY1995-96 - SY2022-23 | ISBE keeps only the current crosswalk in their [Directory of Educational Entities](https://www.isbe.net/pages/data-analysis-directories.aspx) <br>but since CPS has to report to ISBE they presumably have the crosswalk somewhere. | 
| School ID - Budget Unit crosswalks | SY1995-96 - SY2022-23 |

*** 1. General note on hierachy of data format preference: 1) some type of electronic data structure that is easily transformed into a table - csv, txt, etc. 2) pdfs/images.

**Notes on CPS data:**
1. unit id (CPS): A 4 digit numeric id for each school, central office department, area office, or other special operating entity [(CPS FY 2010 budget, p. 324)](https://www.cps.edu/globalassets/cps-pages/about-cps/finance/budget/budget-2010/0910_budget.pdf). This **is not** a budget unit ID (re: in budgets, 6 digit alpha-numeric unique id beginning with "U") or a department/unit number (re: employee position files, a 5 digit numeric unique id -- the budget id sans the "U").
2. areas versus networks - these appear to be the same function under different names. Prior to SY 2011-2012 CPS was divided into areas which head area instructional offices created "to support and oversee groups of elementary school principals" [(Higgins, Grossman, Cheng, p. 1)](https://projects.iq.harvard.edu/files/pelp/files/pel053p2.pdf) and specifically instructional leadership and principal succession [(ibid. p 3)](https://projects.iq.harvard.edu/files/pelp/files/pel053p2.pdf).Networks seemingly do the same thing "The system is designed to support the unique needs of CPS elementary and high schools and their school leaders" [(Networks,CPS website)](https://www.cps.edu/schools/networks/). Though there is a caveat that points to perhaps a policy change based on the policies and practices of area instructional officers: "By eliminating a one-size-fits-all network support model, schools benefit by having support that focuses exclusively on their needs" (ibid.).
3. [Attendance Over Time](https://www.cps.edu/about/district-data/metrics/) 2003-2022 has what appears to be a full list of school ids: 857 in total.
4. Accountability reports - https://www.cps.edu/about/district-data/metrics/accountability-reports/

[Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

$\textcolor{purple}{\text{a reminder on how to change the color of text}}$

- [ ] checklist
- [x] cheeeeck! 

_________________________________________________________________________________________________________________________________
### Manuel's work

Scripts/Python: Contains four python files that I created.

*variables_json.py and variables_json_2017.py

These both are created to create a traceable way of knowing which are the original names of the variables and the final names determined by the naming convention. They would need to be updated to reflect new names for the same variables. The variables_json.py one we will have the variables for years 2018 and onwards, while the variables_json_2017.py will be used for every year from 2017 and back. **It's very important to note that variables will have to be added so the order reamins the same**. This is, if for a year we have the same group of variables with a difference of "2014-2015" vs "2015-2016" at the end of the variable name, you should add one group right after the other (and not at the end of the dictionary). They both create a dictionary for each of the four datasets we create. For districts and for schools we create two datasets one for the long list of variables provided and one for the short list.

**It is important to run this files before running the files that generate the dataframes because those python files use the jsons generated to create said dataframes.**

To run from the main directory:
python3 Scripts/Python/variables_json.py
python3 Scripts/Python/variables_json_2017.py

*isbe18_22.py

This python file creates the four datasets that will contain all the ISBE Report Cards information for all the years. However, running this file will only generate the datasets for the years 2018-2022, and it will need to be updated for following years. The second python file for the ISBE Report Cards, adds the files for previous years below this one. In this sense, it is imperative that one runs this file first. 

Main caveats:
-Years 2018 and 2019 have a difference in the name of the tab for financial data, so I include an ifelse to address this.
-Missing variables for specific years were included filled with Na's
-2018 has missing data for a large group of variables, and that group of variables also got the same treatment with the Na's

The main strategy to address unavailable variables for specific years was to first include all the variables that were present for each specific year and then using the dictionary indexes to insert columns with the missing variables filled with Na's at the precise index to maintain the order and consistency. The other critical strategy used was to use the data from the first tab that includes more administrative data and the enrollment and merge them with the financial data for the districts datasets.

To run from the main directory:
python3 Scripts/Python/isbe18_22.py

*isbe17.py

This file is divided into five functions and the main function. The first function (variables_list) imports the variables list from the previously created jsons. The second function (generate_df) handles an extra step that is required because of the format in which ISBE has the data available (txt files). This function converts the txt file to a data frame and, separately, grabs the headers from a separate excel file and makes them the header of the converted data frame. Although it matches for the years analyzed, one has to be careful to make sure that changes over time of data do not change the behavior of this matching. The third and fourth function (school_dfs and district_dfs) create datasets for schools and districts for the long and short list of variables. The strategy for these functions is similar as in the other python file, adding the variables for which we have the data and then adding empty columns for the remaining ones. The fifth function is load and process data, which uses all other functions to create the four clean and filtered dataframes. In the main function we import the datas

Main caveats:
-There is an assumption made here that L.E.P. (Limited English Proficiency) is the same as EL (English Learner) which is used in the 2018-2022 data.
-Because the data did not include the districts id, I had to create the id's using the school's id as a base. This may not get a perfect match with the district id from the other years.
-If one wants to run this file several times (for instance, to check for some slight changes), one first has to run the isbe18_22.py file every time because otherwise we would stack in a way that would duplicate data over and over if we just keep stacking rows on the dataframes since they are updated inplace.

To add more years, one first has to update the variables' json generating file to include the new variables and match them to the variable names we have selected.

To run from the main directory:
python3 Scripts/Python/isbe17.py

The processed datasets are exported to CSV files in the Data/CleanData/Inputs/ISBE/ directory. The files include:

sch_long.csv: School-level data for the long list.
dis_long.csv: District-level data for the long list.
sch_short.csv: School-level data for the short list.
dis_short.csv: District-level data for the short list.

The json files generated by the variables python files are in:
Data/CleanData/ISBEReportCardVars/list_vars_2017_and_earlier.json
Data/CleanData/ISBEReportCardVars/list_vars.json

#### Next Steps

Finally, to continue working with the data one would need to add the txt files and the layout files to the RawData directory, add the variables that are different to the variables python files and run them, and review if there are differences between the variables in one year to the list of variables. If there were any diffference, then the school_dfs and district_dfs would have to be intervened using the year to include if statements to change the vars_missing or vars_not_to_include lists. It is very important at all times in this process that order matters when adding variables.

Final note: the are some numbers with number format for the 2017 year. A quick fix could be made to have them be just numbers anywhere between the first function to the last function.