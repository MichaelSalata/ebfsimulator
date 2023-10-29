# Pulling poverty data by school district in Illinois from 2021 ACS

# Load in tool libraries ----

library(tidyverse)
library(tidycensus)
library(sf)
#library(rgdal)
#library(rgeos)
library(leaflet)
require(scales)
library(reshape2)
library(stringr)

# Set options ----

options(scipen=999)   # R displays large numbers in scientific notion. This command
                      # prevents that.

options(tigris_use_cache = TRUE) # This will allow you to download Census 
                                 # shapefiles when downloading the census data.

setwd("C:/Users/New Hire/Documents/GitHub2/ebfsimulator")

# Installing the Census API key ----

# Using the census API is more convenient to download data 
# and it cuts down on errors since you can see the data sets you are downloading 
# in your script.

# The census API is very well documented. Begin by going to the Census API
# site and requesting a key: https://www.census.gov/data/developers/data-sets.html

# Enter the key into the command below.

# census_api_key("YOUR API KEY GOES HERE") # To install your API key for use in 
                                         # future sessions, run this function 
                                         # with `install = TRUE`.

# variables ----

var21 <- load_variables(2021,"acs5",cache=TRUE)

# Pull

# B14006_ POVERTY STATUS IN THE PAST 12 MONTHS BY SCHOOL ENROLLMENT BY LEVEL OF SCHOOL FOR THE POPULATION 3 YEARS AND OVER

# B17001_ POVERTY STATUS IN THE PAST 12 MONTHS BY SEX BY AGE

# B17006_ POVERTY STATUS IN THE PAST 12 MONTHS OF RELATED CHILDREN UNDER 18 YEARS BY FAMILY TYPE BY AGE OF RELATED CHILDREN UNDER 18 YEARS
# B17010_ POVERTY STATUS IN THE PAST 12 MONTHS OF FAMILIES BY FAMILY TYPE BY PRESENCE OF RELATED CHILDREN UNDER 18 YEARS BY AGE OF RELATED CHILDREN
# B17012_ POVERTY STATUS IN THE PAST 12 MONTHS OF FAMILIES BY HOUSEHOLD TYPE BY NUMBER OF RELATED CHILDREN UNDER 18 YEARS
# B17013_ POVERTY STATUS IN THE PAST 12 MONTHS OF FAMILIES BY HOUSEHOLD TYPE BY NUMBER OF PERSONS IN FAMILY
# B17001_ POVERTY STATUS IN THE PAST 12 MONTHS BY SEX BY AGE

# Census tract polygon variable

cts_cook_poly21 <- get_acs(geography = "tract", variables = "B25041_001", state="IL", county = "Cook", year = 2021, geometry = T)

cts_cook_poly21 <- cts_cook_poly21[,c(1)]

cts_cook_poly21 <- st_transform(cts_cook_poly21,crs = 4326)

ca <- ca <- st_read("origdata/spatial/communityarea//geo_export_21243945-2c1a-4c2a-b559-3b495a8c0d4a.shp")
ca <- st_transform(ca,crs = 4326) #WGS84 coordinate system

# CA names for join later

caName <- st_drop_geometry(ca[,c(2,6)])

# foreign born ---

arab <- get_acs(geography = "tract",
                  variables = "B04004_006",
                  state = "IL",
                  county = "Cook",
                  year = 2021,
                  survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("arab" = "B04004_006")

totpop <- get_acs(geography = "tract",
                  variables = "B05002_001",
                  state = "IL",
                  county = "Cook",
                  year = 2021,
                  survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("totalpop" = "B05002_001")

forborn <- get_acs(geography = "tract",
                    variables = "B05002_013",
                    state = "IL",
                    county = "Cook",
                    year = 2021,
                    survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("foreignborn" = "B05002_013")

chifb <- print(553354/2742119)
# Race -----

totpop <- get_acs(geography = "tract", variables = "B03002_001",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("totalpop" = "B03002_001")
white <-  get_acs(geography = "tract", variables = "B03002_003",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("white" = "B03002_003") 
black <-  get_acs(geography = "tract", variables = "B03002_004",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("black" = "B03002_004")
aian <-   get_acs(geography = "tract", variables = "B03002_005",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("aian" = "B03002_005")
asian <-  get_acs(geography = "tract", variables = "B03002_006",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("asian" = "B03002_006")
nhopi <-  get_acs(geography = "tract", variables = "B03002_007",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("nhopi" = "B03002_007")
other <-  get_acs(geography = "tract", variables = "B03002_008",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("other" = "B03002_008")
twomre <- get_acs(geography = "tract", variables = "B03002_009",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("twoormore" = "B03002_009")
latinx <- get_acs(geography = "tract", variables = "B03002_012",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("latinx" = "B03002_012")

medinc <- get_acs(geography = "tract", variables = "B19013_001",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("medianHHinc" = "B19013_001")

occtot <- get_acs(geography = "tract", variables = "C24010_001",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("occtot" = "C24010_001") #tot
manman <- get_acs(geography = "tract", variables = "C24010_003",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("manman" = "C24010_003") #Estimate!!Total:!!Management, business, science, and arts occupations:
manwom <- get_acs(geography = "tract", variables = "C24010_039",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("manwom" = "C24010_039") #Estimate!!Total:!!Management, business, science, and arts occupations:
serman <- get_acs(geography = "tract", variables = "C24010_019",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("serman" = "C24010_019") #Estimate!!Total:!!Service occupations:
serwom <- get_acs(geography = "tract", variables = "C24010_055",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("serwom" = "C24010_055") #Estimate!!Total:!!Service occupations:
salman <- get_acs(geography = "tract", variables = "C24010_027",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("salman" = "C24010_027") #Estimate!!Total:!!Sales and office occupations:
salwom <- get_acs(geography = "tract", variables = "C24010_063",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("salwom" = "C24010_063") #Estimate!!Total:!!Sales and office occupations:
proman <- get_acs(geography = "tract", variables = "C24010_034",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("proman" = "C24010_034") #Estimate!!Total:!!Production, transportation, and material moving occupations:
prowom <- get_acs(geography = "tract", variables = "C24010_070",state = "IL", county = "Cook", year = 2021, survey = "acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("prowom" = "C24010_070") #Estimate!!Total:!!Production, transportation, and material moving occupations:
  
join <- st_join(ca,st_centroid(cts_cook_poly21),join=st_contains)


fbvar <- var21 |>
  filter(str_detect(name,"B05006"))

fbvar <- fbvar |>
  filter(!str_detect(name,"PR"))

fbtot <- get_acs(geography = "tract",variables="B05006_001",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("forborn tot" = "B05006_001") #forborn tot
fbeeu <- get_acs(geography = "tract",variables="B05006_028",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("eastern eurpoean" = "B05006_028") #eastern eurpoean
fbasi <- get_acs(geography = "tract",variables="B05006_047",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("asian" = "B05006_047") #asian
fbeas <- get_acs(geography = "tract",variables="B05006_048",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("east asian" = "B05006_048") #east asian
fbsea <- get_acs(geography = "tract",variables="B05006_067",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("southeast asian" = "B05006_067") #southeast asian
fbsca <- get_acs(geography = "tract",variables="B05006_056",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("southcentral asian" = "B05006_056") #southcentral asian
fbwas <- get_acs(geography = "tract",variables="B05006_078",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("west asain" = "B05006_078") #west asain
fbafr <- get_acs(geography = "tract",variables="B05006_091",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("total african" = "B05006_091") #total african
fbnaf <- get_acs(geography = "tract",variables="B05006_105",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("northern african" = "B05006_105") #northern african
fbeaf <- get_acs(geography = "tract",variables="B05006_092",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("east african" = "B05006_092") #east african
fblam <- get_acs(geography = "tract",variables="B05006_130",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("latin america" = "B05006_130") #latin america
fbcam <- get_acs(geography = "tract",variables="B05006_144",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("central america" = "B05006_144") #central america
fbsam <- get_acs(geography = "tract",variables="B05006_154",state = "IL",county="Cook",year=2021,survey="acs5") |> pivot_wider(id_cols = GEOID,names_from = variable,values_from = estimate) |> rename("south america" = "B05006_154") #south america


occ <- occtot |>
  left_join(manman,by="GEOID")|>
  left_join(manwom,by="GEOID")|>
  left_join(serman,by="GEOID")|>
  left_join(serwom,by="GEOID")|>
  left_join(salman,by="GEOID")|>
  left_join(salwom,by="GEOID")|>
  left_join(proman,by="GEOID")|>
  left_join(prowom,by="GEOID")

occ$man <- rowSums(occ[, c("manman", "manwom")], na.rm = TRUE)
occ$ser <- rowSums(occ[, c("serman", "serwom")], na.rm = TRUE)
occ$sal <- rowSums(occ[, c("salman", "salwom")], na.rm = TRUE)
occ$pro <- rowSums(occ[, c("proman", "prowom")], na.rm = TRUE)


occ <- occ[,c(1,2,11:14)]

demo <- join[,c(3,6,10)] |>
  left_join(totpop,by="GEOID") |>
  left_join(forborn,by="GEOID") |>
  left_join(totpop,by="GEOID") |>
  left_join(white ,by="GEOID") |>
  left_join(black ,by="GEOID") |>
  left_join(aian  ,by="GEOID") |>
  left_join(asian ,by="GEOID") |>
  left_join(nhopi ,by="GEOID") |>
  left_join(other ,by="GEOID") |>
  left_join(twomre,by="GEOID") |>
  left_join(latinx,by="GEOID") |>
  left_join(medinc,by="GEOID") |>
  left_join(occ,by="GEOID") |>
  left_join(fbtot,by="GEOID") |>
  left_join(fbeeu,by="GEOID") |>
  left_join(fbasi,by="GEOID") |>
  left_join(fbeas,by="GEOID") |>
  left_join(fbsea,by="GEOID") |>
  left_join(fbsca,by="GEOID") |>
  left_join(fbwas,by="GEOID") |>
  left_join(fbafr,by="GEOID") |>
  left_join(fbnaf,by="GEOID") |>
  left_join(fbeaf,by="GEOID") |>
  left_join(fblam,by="GEOID") |>
  left_join(fbcam,by="GEOID") |>
  left_join(fbsam,by="GEOID")

democsv <- st_drop_geometry(demo)

demoap <- democsv |>
  filter(community == "ALBANY PARK")

write_csv(demoap,"data/APdemographicsv1.csv")


