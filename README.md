![](https://media.giphy.com/media/v1.Y2lkPTc5MGI3NjExMzV5NTN2eTFvczRiamkxdm14ZnN5bmJmOHB1NDJlYzFmbWkyY21zeCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/hFaB5Cjj8sVeYEtWjI/giphy.gif)

# Micaelan/Chris check-in meetings

### Any important notes from check-ins
- Save calculation files as 02a,b,c,etc
- MG finished racial surveys
- il_fy22_roe_li_data_raw has the ROE RCDT crosswalk
------------------------------------------

### Running list of things to discuss 
### <sup> (_we can delete if/when the list begins to extend until infinity_) <sup>
- delete total rows in input script when there are totals.
- help problem solving an issue on the AFR script. The AFR excel files are sometimes up loaded multiple times. In 2022, the revised uploads ended in _2 or (2). In prior years, they ended in (revised - #). I'm trying to find a way to automate selecting the most recent upload. For one year this would be easy but I'd like to write it so that it covers revised uploads in all the years.
- thought on DSI - why don't we co-lead the students? that way if one of us gets swamped with something else the other can stand in during the weekly meetings. plus from an operational standpoint it'd be good for both of us to know what's going on with the data cleaning -- issues arisings and such.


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
|CPS School Actions API Documentation | 4 |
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


**Notes on CPS data:**
1. unit id (CPS): A 4 digit numeric id for each school, central office department, area office, or other special operating entity [(CPS FY 2010 budget, p. 324)](https://www.cps.edu/globalassets/cps-pages/about-cps/finance/budget/budget-2010/0910_budget.pdf). This **is not** a budget unit ID (re: in budgets, 6 digit alpha-numeric unique id beginning with "U") or a department/unit number (re: employee position files, a 5 digit numeric unique id -- the budget id sans the "U").
2. areas versus networks - these appear to be the same function under different names. Prior to SY 2011-2012 CPS was divided into areas which head area instructional offices created "to support and oversee groups of elementary school principals" [(Higgins, Grossman, Cheng, p. 1)](https://projects.iq.harvard.edu/files/pelp/files/pel053p2.pdf) and specifically instructional leadership and principal succession [(ibid. p 3)](https://projects.iq.harvard.edu/files/pelp/files/pel053p2.pdf).Networks seemingly do the same thing "The system is designed to support the unique needs of CPS elementary and high schools and their school leaders" [(Networks,CPS website)](https://www.cps.edu/schools/networks/). Though there is a caveat that points to perhaps a policy change based on the policies and practices of area instructional officers: "By eliminating a one-size-fits-all network support model, schools benefit by having support that focuses exclusively on their needs" (ibid.).
3. [Attendance Over Time](https://www.cps.edu/about/district-data/metrics/) 2003-2022 has what appears to be a full list of school ids: 857 in total.
4. Accountability reports - https://www.cps.edu/about/district-data/metrics/accountability-reports/

[Basic writing and formatting syntax](https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax)

$\textcolor{purple}{\text{a reminder on how to change the color of text}}$

- [ ] checklist
- [x] cheeeeck! 

