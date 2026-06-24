# ebfsimulator

`ebfsimulator` is a research codebase for reconstructing and experimenting with Illinois' Evidence-Based Funding (EBF) formula. The repository combines two related workflows:

1. A district-level EBF calculator and Dash app that re-runs major parts of the EBF formula with editable assumptions.
2. A data ingestion pipeline for ISBE Report Card files and other supporting state education finance inputs.

The project appears to have been built as a working research environment rather than a packaged library. The code is useful, but parts of it are still prototype-quality: some scripts are portable and use relative paths, while others still assume machine-specific local file paths.

## What this project does

At a high level, the repository is trying to answer questions like:

- What happens to district adequacy targets and funding when EBF assumptions change?
- How closely can the model reproduce official ISBE EBF workbook outputs?
- How can multi-year ISBE Report Card data be standardized into analysis-ready district- and school-level datasets?

Based on the current code and commit history, the calculator work includes:

- core investments
- additional investments
- per-student investments
- base calculation steps
- local capacity target calculations
- tier and allocation comparison work
- an interactive Dash interface for changing model assumptions

## Main components

### 1. Dash EBF simulator

The app entry point is [DashApp/DashAppMain.py](/home/mike/Documents/projects/ebfsimulator/DashApp/DashAppMain.py). It imports the model code from [DashApp/OOPmodel.py](/home/mike/Documents/projects/ebfsimulator/DashApp/OOPmodel.py) and currently:

- loads pre-cleaned district-level EBF input files from `Data/CleanData/Inputs/DistrictLevel`
- initializes a baseline FY2023 model
- exposes a small set of editable assumptions in the UI
- recalculates outputs and plots baseline vs. updated adequacy targets
- allows exporting calculation tables to Excel

The current app is configured to run on `127.0.0.1:8050`.

### 2. District-level EBF data cleaning

The main cleaning script is [Scripts/Python/CleanAllEBFData_2023-09-21.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/CleanAllEBFData_2023-09-21.py). Its purpose is to extract and normalize data from the official EBF calculation workbook into CSV inputs used by the simulator.

It pulls and exports several groups of files, including:

- control-variable tables
- enrollment and demographic inputs
- local capacity target inputs
- per-student investment inputs
- tier-related tables

Cleaned district-level folders currently present in this repository:

- `Data/CleanData/Inputs/DistrictLevel/ILFY18`
- `Data/CleanData/Inputs/DistrictLevel/ILFY19`
- `Data/CleanData/Inputs/DistrictLevel/ILFY20`
- `Data/CleanData/Inputs/DistrictLevel/ILFY22`
- `Data/CleanData/Inputs/DistrictLevel/ILFY23`

There is code history for FY2024 cleaning, but an `ILFY24` cleaned folder is not currently present in the checked-in data.

### 3. ISBE Report Card harmonization

The ISBE workflow standardizes multi-year Report Card files into four analysis-ready CSVs:

- `sch_long.csv`
- `sch_short.csv`
- `dis_long.csv`
- `dis_short.csv`

The main scripts are:

- [Scripts/Python/variables_json.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/variables_json.py): creates variable maps for 2018 and later Report Card files.
- [Scripts/Python/variables_json_2017.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/variables_json_2017.py): creates variable maps for 2017 and earlier files.
- [Scripts/Python/isbe18_22.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/isbe18_22.py): processes Excel-format ISBE Report Card files for 2018-2022 using relative paths.
- [Scripts/Python/isbe_17.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/isbe_17.py): processes older text-format ISBE Report Card files and appends earlier years.

Outputs are written to `Data/CleanData/Inputs/ISBE`, which currently contains all four harmonized CSVs.

## Repository layout

```text
DashApp/                  Dash application and object-oriented EBF model
Data/
  CleanData/
    Inputs/
      DistrictLevel/      Clean EBF calculator inputs by fiscal year
      ISBE/               Harmonized ISBE Report Card outputs
    IsbeReportCardVars/   Variable dictionaries and harmonization metadata
  RawData/                Source workbooks, Report Card files, and raw inputs
DataDicts/                Excel data dictionaries
Information/              Notes, comparisons, legislation text, and research files
Scripts/
  Python/                 Data cleaning, harmonization, and comparison scripts
  R scripts/              Earlier or parallel EBF cleaning/calculation scripts
```

## How the workflows fit together

### District-level simulator workflow

1. Start from an ISBE EBF workbook in `Data/RawData/EBFCalcWorkbooks`.
2. Run the cleaning script to export year-specific CSVs into `Data/CleanData/Inputs/DistrictLevel/ILFYxx`.
3. Launc  h the Dash app.
4. The app loads the cleaned inputs, constructs the calculation objects, and lets you compare baseline vs. edited assumptions.

### ISBE Report Card workflow

1. Place raw ISBE Report Card files in `Data/RawData/ISBEReportCard`.
2. Generate or update the variable mapping JSON files.
3. Run the 2018+ processor.
4. Run the pre-2018 processor to append older years.
5. Use the consolidated outputs in `Data/CleanData/Inputs/ISBE` for analysis.

## Data flow diagram

The project has two primary data pipelines: one that rebuilds district-level EBF calculator inputs for the simulator, and one that harmonizes ISBE Report Card files for downstream analysis.

```mermaid
flowchart LR
  subgraph RawInputs[Raw inputs]
    EBFWb[EBF calculation workbooks\nData/RawData/EBFCalcWorkbooks]
    IRCNew[ISBE Report Card Excel files\n2018-2022]
    IRCOld[ISBE Report Card text files + layouts\n2017 and earlier]
    VarMeta[Variable selection files\nData/CleanData/IsbeReportCardVars]
    RefInfo[Reference and comparison materials\nInformation and DataDicts]
  end

  subgraph EBFPipeline[District-level EBF simulator pipeline]
    CleanEBF[CleanAllEBFData_2023-09-21.py\nextracts workbook tabs into CSVs]
    DistrictCSV[Clean district-level input folders\nData/CleanData/Inputs/DistrictLevel/ILFYxx]
    ModelLoad[OOPmodel.py\nloads CV, source, and tier dictionaries]
    ModelCalc[EBF model classes\ncontrolvar, AI, CI, PSI, BC1, LCT, BC2]
    DashApp[DashAppMain.py\ninteractive assumption editing]
    DashOut[Dash outputs\nplots and downloadable Excel]
  end

  subgraph ISBEPipeline[ISBE Report Card harmonization pipeline]
    VarsNew[variables_json.py\nbuilds 2018+ variable maps]
    VarsOld[variables_json_2017.py\nbuilds pre-2018 variable maps]
    JsonMaps[list_vars.json\nlist_vars_2017_and_earlier.json]
    ProcNew[isbe18_22.py\nstandardizes 2018-2022 Excel files]
    ProcOld[isbe_17.py\nstandardizes pre-2018 text files]
    ISBEOut[Harmonized outputs\nData/CleanData/Inputs/ISBE\nsch_long, sch_short, dis_long, dis_short]
  end

  EBFWb --> CleanEBF
  CleanEBF --> DistrictCSV
  DistrictCSV --> ModelLoad
  ModelLoad --> ModelCalc
  ModelCalc --> DashApp
  DashApp --> DashOut

  VarMeta --> VarsNew
  VarMeta --> VarsOld
  VarsNew --> JsonMaps
  VarsOld --> JsonMaps
  IRCNew --> ProcNew
  IRCOld --> ProcOld
  JsonMaps --> ProcNew
  JsonMaps --> ProcOld
  ProcNew --> ISBEOut
  ProcOld --> ISBEOut

  RefInfo -. validation and comparison .-> CleanEBF
  RefInfo -. validation and comparison .-> ModelCalc
  ISBEOut -. analysis inputs .-> RefInfo
```

In practice, the simulator depends on the district-level CSVs generated from the EBF workbooks, while the Report Card pipeline produces a separate standardized analysis dataset. The two streams share the same repository and reference materials, but they serve different downstream uses.

## Running the code

This repository does not currently include a pinned environment file such as `requirements.txt` or `environment.yml`. From the imports used in the active Python code, you should expect to need at least:

- `pandas`
- `numpy`
- `scipy`
- `dash`
- `plotly`
- `dash-bootstrap-components`
- `openpyxl`

### Run the Dash app

From the repository root:

```bash
python3 DashApp/DashAppMain.py
```

Then open `http://127.0.0.1:8050` in a browser.

Important caveat: the app depends on the cleaned district-level CSV structure already being present under `Data/CleanData/Inputs/DistrictLevel`.

### Rebuild ISBE Report Card outputs

From the repository root:

```bash
python3 Scripts/Python/variables_json.py
python3 Scripts/Python/variables_json_2017.py
python3 Scripts/Python/isbe18_22.py
python3 Scripts/Python/isbe_17.py
```

This order matters. The processing scripts rely on the JSON variable maps generated by the `variables_json` scripts.

## Key files

- [DashApp/DashAppMain.py](/home/mike/Documents/projects/ebfsimulator/DashApp/DashAppMain.py): Dash UI and callbacks.
- [DashApp/OOPmodel.py](/home/mike/Documents/projects/ebfsimulator/DashApp/OOPmodel.py): core model classes and multi-year input loading.
- [Scripts/Python/CleanAllEBFData_2023-09-21.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/CleanAllEBFData_2023-09-21.py): exports cleaned district-level EBF inputs from workbook tabs.
- [Scripts/Python/Tier1Tier2Finder.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/Tier1Tier2Finder.py): comparison work for tier cutoffs and funding allocations against ISBE outputs.
- [Scripts/Python/isbe18_22.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/isbe18_22.py): harmonizes 2018-2022 ISBE Report Card Excel files.
- [Scripts/Python/isbe_17.py](/home/mike/Documents/projects/ebfsimulator/Scripts/Python/isbe_17.py): harmonizes pre-2018 text-format Report Card files.
- [Data/CleanData/IsbeReportCardVars/list_vars.json](/home/mike/Documents/projects/ebfsimulator/Data/CleanData/IsbeReportCardVars/list_vars.json): variable mapping for newer Report Card files.
- [Data/CleanData/IsbeReportCardVars/list_vars_2017_and_earlier.json](/home/mike/Documents/projects/ebfsimulator/Data/CleanData/IsbeReportCardVars/list_vars_2017_and_earlier.json): variable mapping for older Report Card files.

## What the git history says

The commit history shows a clear progression:

- early work focused on standing up the Dash app and implementing the EBF calculation classes
- subsequent work added per-student investments, base calculation logic, and local capacity target calculations
- later commits focused on matching official ISBE workbook outputs more closely and fixing path issues
- a parallel stream added the ISBE Report Card harmonization scripts and documentation for extending them across years
- recent commits added or prepared FY2024 cleaning support and resolved relative-path merge issues

In other words, this repo is best understood as a living research model of the Illinois EBF formula plus supporting data pipelines, not as a polished end-user product.

## Known limitations

- Some scripts still contain hard-coded Windows or user-specific paths and will need local edits before they run on another machine.
- The app and scripts are not packaged as a reusable Python module.
- There is no dependency lockfile or reproducible environment definition.
- There are no automated tests in the repository.
- Data availability is uneven across years; for example, the cleaned district-level folders currently skip FY2021.
- Several scripts were written for one-off research tasks or validation exercises and may require manual inspection when extending to new years.

## Suggested next cleanup steps

If you plan to keep working in this repository, the highest-value improvements would be:

1. Add a real Python environment file such as `requirements.txt` or `environment.yml`.
2. Replace remaining hard-coded paths with `pathlib`-based relative paths.
3. Split the active workflows into clearly named entry-point scripts.
4. Add a small smoke test for the Dash model load and the ISBE harmonization outputs.
5. Move research notes and meeting notes out of the main README into `Information/` or a `docs/` folder.
