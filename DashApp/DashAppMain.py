# -*- coding: utf-8 -*-
"""
Created on Tue Sep  5 14:53:17 2023

@author: Micaelan Valesky
"""
# to run app on localhost, cd to repo's Scripts/Python and type
#   'python DashAppMain.py' in terminal (ask MVG if you need help with
#   this, as python will need to be in your PATH; MVG uses git bash to run)
# then navigate to local host IP (127.0.0.1:8050) in your browser

import dash
from dash import Dash, html, dash_table, dcc, callback, Output, Input, State
import pandas as pd
import plotly.express as px
import dash_bootstrap_components as dbc
import OOPmodel as model

# import numpy as np
# import os

# path = r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs\ILFY23"
# files = os.listdir(path)

# cvdfdict = {}
# for file in files:
#     #read in cv files
#     if "controlvariable" in file:
#         df = pd.read_csv(f"{path}\{file}")
#         #trim file title
#         keyname = file.removesuffix('_controlvariable.csv')
#         keyname = f"{keyname}CV"
#         #slap that in a df dict
#         cvdfdict[keyname] = df
        
# sourcedf = {}
# for file in files:
#     #read in file
#     if ("il" in file) | ("clean" in file):
#         df = pd.read_csv(f"{path}\{file}")
#         #trim '.csv' from file title
#         keyname = file.removesuffix('.csv')
#         #trim file names for ease of use
#         if "il" in keyname:
#             keyname = keyname.removeprefix('il_fy23_')
#             df = df.sort_values(by='distid', ignore_index=True)
#         if "clean" in keyname:
#             keyname = keyname.removesuffix('_clean')
#             df = df.sort_values(by='distid', ignore_index=True)
    
#         sourcedf[keyname] = df


#### Stylesheet ########################################################
#dbc_css = "https://cdn.jsdelivr.net/gh/AnnMarieW/dash-bootstrap-templates/dbc.min.css"

#### App Instance #####################################################
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])


#### Navbar ############################################################
# Input

# Output
navbar = dbc.Nav(className="nav nav-pills", children=[
    ## logo/home
    dbc.NavItem(html.Img(src=dash.get_asset_url('logoipsum-291.svg'))),
    ## about
    dbc.NavItem(html.Div([
        dbc.NavLink("About", href="/", id="about-popover", active=False),
        dbc.Popover(id="about", is_open=False, target="about-popover", children=[
            dbc.PopoverHeader("How it works"), dbc.PopoverBody("some text about EBF")
        ])
    ])),
    ## links
    dbc.DropdownMenu(label="Links", nav=True, children=[
        dbc.DropdownMenuItem([html.I(className="dropdown-item"), "Kids First Chicago"], href="https://kidsfirstchicago.org/", target="_blank"), 
        dbc.DropdownMenuItem([html.I(className="dropdown-item"), "Here, Google it yourself"], href="https://google.com", target="_blank")
    ])
])

# Callbacks
@app.callback(
    output=[
        Output(component_id="about", component_property="is_open"),
        Output(component_id="about-popover", component_property="active")],
    inputs=[
        Input(component_id="about-popover", component_property="n_clicks")],
    state=[
        State("about","is_open"), State("about-popover","active")])
def about_popover(n, is_open, active):
    if n:
        return not is_open, active
    return is_open, active


#### Body ##############################################################
# Input
inputs = dbc.FormGroup([
    dcc.Input(id="proto-sch", placeholder="Number of 9-12 Grade Students per School",
              type="number", value=model.basecv.protosch9_12)])

#### App Layout ########################################################
app.layout = dbc.Container(fluid=True, children=[
    html.H1("EBF Simulator", id="nav-pills"),
    navbar,
    html.Br(),html.Br(),html.Br(),
    ])

app.run(host='127.0.0.1', port='7080', proxy=None, debug=False)
# if __name__ == '__main__':
#     app.run_server(host="0.0.0.0", port="8050")



























