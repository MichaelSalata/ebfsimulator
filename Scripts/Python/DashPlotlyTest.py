# -*- coding: utf-8 -*-
"""
Created on Fri Aug  4 12:46:21 2023

@author: Micaelan Valesky
"""

from dash import Dash, html, dash_table, dcc, callback, Output, Input
import pandas as pd
import plotly.express as px

#current thoughts
#   maybe have a preloaded set(s) with all the calculations at baseline
#   create input options for control variables? which ones?
#   upon changing control variables, have a input delay and 'submit' button
#       so we're not running the calculations with each individual change
#   try to have calcs run client side? looks like I might have to translate
#       code to JS for this? though it might not be necessary to run
#       client side... might be fast enough without

# to run app on localhost, cd to repo's Scripts/Python and type
#   'python DashPlotlyTest.py' in terminal (ask MVG if you need help with
#   this, as python will need to be in your PATH; MVG uses git bash to run)

df = pd.read_csv(r"C:\Users\Micaelan Valesky\Documents\ebfStuff\repos\ebfsimulator\CleanData\Inputs\ILFY23\il_fy23_enroll_all.csv")


app = Dash(__name__)

app.layout = html.Div([
    html.Div(children='Test with data and graph'),
    html.Hr(),
    dcc.RadioItems(options=['orgtype', 'county', 'tot_ase'], value='tot_ase',
                   id='controls-and-radio-item'),
    dash_table.DataTable(data=df.to_dict('records'), page_size=10),
    dcc.Graph(figure={}, id='controls-and-graph')
    ])

@callback(
    Output(component_id='controls-and-graph', component_property='figure'),
    Input(component_id='controls-and-radio-item', component_property='value'))

def update_Graph(col_chosen):
    fig = px.histogram(df, x='total', y=col_chosen, histfunc='avg')
    return fig

if __name__ == '__main__':
    app.run(debug=True)














