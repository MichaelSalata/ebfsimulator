# -*- coding: utf-8 -*-
"""
Created on Tue Sep  5 14:53:17 2023

@author: Micaelan Valesky
"""
# to run app on local host, run this script,
# then navigate to local host IP (type "127.0.0.1:7080") in your browser

# be able to graph differences based on different assumptions (base vs. edited)
# adequacy target, alter class size

import dash
from dash import Dash, html, dash_table, dcc, callback, Output, Input, State
import pandas as pd
import plotly.express as px
from plotly import graph_objs as go
import dash_bootstrap_components as dbc
import OOPmodel as model

# NOTES TO SELF
# REMEMBER THAT YOU WILL HAVE TO INIT CV FOR RESPECTIVE YEAR B4 DOING CALCS

#### Stylesheet ########################################################
#dbc_css = "https://cdn.jsdelivr.net/gh/AnnMarieW/dash-bootstrap-templates/dbc.min.css"

#### App Instance #####################################################
app = Dash(__name__, external_stylesheets=[dbc.themes.FLATLY])

#### Immutable 2023 models (EBF calculations) ###############################        
# cv_base = model.controlvar(model.cvdfdict_all['FY2023_CV'])
# AI_base = model.additionalInvestments(cv_base, model.sourcedf_all['FY2023_source'])
# CI_base = model.coreInvestments(cv_base, model.sourcedf_all['FY2023_source'], AI_base.SubTCDfte.loc[:,'SubTCDfte'], AI_base.IAfte_sp.loc[:,'count_FTE'])
# PSI_base = model.perStudInvest(cv_base, model.sourcedf_all['FY2023_source'], CI_base.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI_base.tot_cost.loc[:,'tot_cost'], 2023)
# BC1_base = model.baseCalc1(cv_base, model.sourcedf_all['FY2023_source'],CI_base.tot_cost.loc[:,'total_cost'], AI_base.tot_cost.loc[:,'tot_cost'],PSI_base.tot_cost_cwi, PSI_base.tot_cost_nocwi)
# LCT_base = model.LCT(cv_base, model.sourcedf_all['FY2023_source'], BC1_base.final_ad_target, BC1_base.final_ad_targ_perstud, 2023)
# BC2_base = model.baseCalc2(model.sourcedf_all['FY2023_source'], model.tierdict_all['FY2023_tier'], LCT_base.adj_base_fund_min, LCT_base.fin_adj_lct, LCT_base.fin_res, LCT_base.fin_perc_ad, BC1_base.final_ad_target, LCT_base.lcp, 2023)
# #
cv_base = model.controlvar(model.cvdfdict_all['FY2023_CV'])
AI_base = model.additionalInvestments(cv_base, model.sourcedf_all['FY2023_source'])
CI_base = model.coreInvestments(cv_base, model.sourcedf_all['FY2023_source'], AI_base.SubTCDfte.loc[:,'SubTCDfte'], AI_base.IAfte_sp.loc[:,'count_FTE'])
PSI_base = model.perStudInvest(cv_base, model.sourcedf_all['FY2023_source'], CI_base.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI_base.tot_cost.loc[:,'tot_cost'], 2023)
BC1_base = model.baseCalc1(cv_base, model.sourcedf_all['FY2023_source'],CI_base.tot_cost.loc[:,'total_cost'], AI_base.tot_cost.loc[:,'tot_cost'],PSI_base.tot_cost_cwi, PSI_base.tot_cost_nocwi)
LCT_base = model.LCT(model.cvdfdict_all['FY2023_CV'], model.sourcedf_all['FY2023_source'], BC1_base.final_ad_target, BC1_base.final_ad_targ_perstud, 2023)
BC2_base = model.baseCalc2(model.sourcedf_all['FY2023_source'], model.tierdict_all['FY2023_tier'], LCT_base.adj_base_fund_min, LCT_base.fin_adj_lct, LCT_base.fin_res, LCT_base.fin_perc_ad, BC1_base.final_ad_target, LCT_base.lcp, 2023, LCT_base.bfm)
 


#### Mutable 2023 models (EBF calculations) #################################
cv = model.controlvar(model.cvdfdict_all['FY2023_CV'])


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
@callback(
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
# Inputs
classSizeInput = html.Div(
    [
     dbc.Label("Number of Students Per Low-Income Class"), #what on earth does this even mean? should know rationale
     dcc.Input(id="k3-li-classSize", placeholder="Number of Students",
               type="number", value=cv.classsizek_3_li),
     html.Br(),
     dbc.FormText("Grades K-3, Low-income"),
     dbc.FormFeedback("Please enter a whole number.", type="invalid"),
     
     html.Br(),html.Br(),
     
     dcc.Input(id="412-li-classSize", placeholder="Number of Students",
               type="number", value=cv.classsize4_8_li),
     html.Br(),
     dbc.FormText("Grades 4-12, Low-income"),
     dbc.FormFeedback("Please enter a whole number.", type="invalid"),
     
     html.Br(),html.Br(),
     ## run button
     dbc.Button("run", id="run", color="primary")
     
     ]
    )

graphPane = html.Div([
    html.H4('This is where a graph goes'),
    html.Button('Download Excel', id='btn_csv'),
    dcc.Download(id='download-df-csv'),
    dcc.Graph(id='graph')
    ])


# Graph output: Final Adequacy Target
@callback(
        Output(component_id='graph', component_property='figure'),
        Input(component_id='run', component_property='n_clicks'),
        State(component_id='k3-li-classSize', component_property='value'),
        State(component_id='412-li-classSize', component_property='value')
    )
def results(n_clicks, li_k3_classsize, li_412_classsize):
    # save input as new control variable value
    cv.classsizek_3_li = li_k3_classsize
    cv.classsize4_8_li = li_412_classsize
    
    # maintain low income to non low income ratio?
    # note that the model will save 4-8 as 9-12 class size as well, 
    #   as these are the same in the EBF doc
    # update 10/25: MVG does not believe the low income / nonli ratio
    #   should be maintained. class size was determined by effect size
    #   of research, li was independently analyzed. Also, the PPP rationale
    #   indicates smaller class sizes promote better outcomes-- might influence
    #   recommended li class size
    # nonlik3 = round((cv.classsizek_3_li*100)/75)
    # nonli412 = round((cv.classsize4_8_li*100)/80)
    
    # cv.classsizek_3_noli = nonlik3
    # cv.classsize4_8_noli = nonli412
    
    # run all necessary calcs, will need to make a variable/input for year
    # AI = model.additionalInvestments(cv, model.sourcedf_all['FY2023_source'])
    # CI = model.coreInvestments(cv, model.sourcedf_all['FY2023_source'], AI.SubTCDfte, AI.IAfte_sp.loc[:,'count_FTE'])
    # PSI = model.perStudInvest(cv, model.sourcedf_all['FY2023_source'], CI.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI.tot_cost, 2023)
    # BC1 = model.baseCalc1(cv, model.sourcedf_all['FY2023_source'],CI.tot_cost.loc[:,'total_cost'], AI.tot_cost,PSI.tot_cost_cwi, PSI.tot_cost_nocwi)

    # AI = model.additionalInvestments(cv, model.sourcedf_all['FY2023_source'])
    # CI = model.coreInvestments(cv, model.sourcedf_all['FY2023_source'], AI.SubTCDfte.loc[:,'SubTCDfte'], AI.IAfte_sp.loc[:,'count_FTE'])
    # PSI = model.perStudInvest(cv, model.sourcedf_all['FY2023_source'], CI.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI.tot_cost.loc[:,'tot_cost'], 2023)
    # BC1 = model.baseCalc1(cv, model.sourcedf_all['FY2023_source'],CI.tot_cost.loc[:,'total_cost'], AI.tot_cost.loc[:,'tot_cost'],PSI.tot_cost_cwi, PSI.tot_cost_nocwi)
    # LCT = model.LCT(cv, model.sourcedf_all['FY2023_source'], BC1.final_ad_target, BC1.final_ad_targ_perstud, 2023)
    # BC2 = model.baseCalc2(model.sourcedf_all['FY2023_source'], model.tierdict_all['FY2023_tier'], LCT.adj_base_fund_min, LCT.fin_adj_lct, LCT.fin_res, LCT.fin_perc_ad, BC1.final_ad_target, LCT.lcp, 2023)

    AI = model.additionalInvestments(cv, model.sourcedf_all['FY2023_source'])
    CI = model.coreInvestments(cv, model.sourcedf_all['FY2023_source'], AI.SubTCDfte.loc[:,'SubTCDfte'], AI.IAfte_sp.loc[:,'count_FTE'])
    PSI = model.perStudInvest(cv, model.sourcedf_all['FY2023_source'], CI.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI.tot_cost.loc[:,'tot_cost'], 2023)
    BC1 = model.baseCalc1(cv, model.sourcedf_all['FY2023_source'],CI.tot_cost.loc[:,'total_cost'], AI.tot_cost.loc[:,'tot_cost'],PSI.tot_cost_cwi, PSI.tot_cost_nocwi)
    LCT = model.LCT(model.cvdfdict_all['FY2023_CV'], model.sourcedf_all['FY2023_source'], BC1.final_ad_target, BC1.final_ad_targ_perstud, 2023)
    BC2 = model.baseCalc2(model.sourcedf_all['FY2023_source'], model.tierdict_all['FY2023_tier'], LCT.adj_base_fund_min, LCT.fin_adj_lct, LCT.fin_res, LCT.fin_perc_ad, BC1.final_ad_target, LCT.lcp, 2023, LCT.bfm)
     
    
    global combined
    combined = model.combine(BC1_base, BC1, BC2_base, BC2, CI_base, CI, PSI_base, PSI, AI_base, AI, LCT_base, LCT)
    
    # for testing purposes, just grab the first ten schools
    schname = BC1.df_full.iloc[0:10,2]
    altereddata = pd.concat([schname, BC1.df_full.iloc[0:10,-6]], axis=1)
    basedata = pd.concat([schname, BC1_base.df_full.iloc[0:10,-6]], axis=1)
    
    #build figure
    fig = go.Figure()
    
    fig.add_bar(x=basedata.loc[:,'distname'], y=basedata.loc[:,'final_adequacy_target'], name='Original EBF')
    fig.add_bar(x=altereddata.loc[:,'distname'], y=altereddata.loc[:,'final_adequacy_target'], width = 0.5, name='Updated EBF')
    
    fig.update_layout(yaxis_title='Final Adequacy Target (Adjusted for Regionalization Factor)',
                       xaxis_title='District',
                       barmode='overlay',
                       xaxis = dict(tickfont=dict(size=11)),
                       transition_duration=750)
    fig.update_yaxes({"title_font_size" : 12})
    
    
    # fig = {
    #     'data' : [go.Bar(x=altereddata.loc[:,'distname'], y=altereddata.loc[:,'final_adequacy_target']),
    #              go.Bar(x=basedata.loc[:,'distname'], y=basedata.loc[:,'final_adequacy_target'], width=0.5)],
    #              # go.Bar(x=altereddata.loc[:,'distname'], y=[70000000, 70000000, 70000000, 70000000, 70000000, 70000000, 70000000, 70000000, 70000000, 70000000],
    #              #        width=0.5)],
    #     'layout' : go.Layout(barmode='overlay')
    #     }
    # fig.update_yaxes(
    #     title_text = "Final Adequacy Target (Adjusted for Regionalization",
    #     title_standoff = 15)
    # fig.updatexaxes(
    #     title_text = "District",
    #     title_standoff = 15)

    
    return fig
    
@callback(
    Output('download-df-csv', 'data'),
    Input('btn_csv', 'n_clicks'),
    prevent_initial_call=True,
    )
def dwnld(n_clicks):
    
    # # save input as new control variable value
    # cv.classsizek_3_li = li_k3_classsize
    # cv.classsize4_8_li = li_412_classsize
    
    # AI = model.additionalInvestments(cv, model.sourcedf_all['FY2023_source'])
    # CI = model.coreInvestments(cv, model.sourcedf_all['FY2023_source'], AI.SubTCDfte.loc[:,'SubTCDfte'], AI.IAfte_sp.loc[:,'count_FTE'])
    # PSI = model.perStudInvest(cv, model.sourcedf_all['FY2023_source'], CI.tot_sal_cost_nosub.loc[:,'total_cost_no_sub'],AI.tot_cost.loc[:,'tot_cost'], 2023)
    # BC1 = model.baseCalc1(cv, model.sourcedf_all['FY2023_source'],CI.tot_cost.loc[:,'total_cost'], AI.tot_cost.loc[:,'tot_cost'],PSI.tot_cost_cwi, PSI.tot_cost_nocwi)
    # LCT = model.LCT(cv, model.sourcedf_all['FY2023_source'], BC1.final_ad_target, BC1.final_ad_targ_perstud, 2023)
    # BC2 = model.baseCalc2(model.sourcedf_all['FY2023_source'], model.tierdict_all['FY2023_tier'], LCT.bfm, LCT.fin_adj_lct, LCT.fin_res, LCT.fin_perc_ad, BC1.final_ad_target, LCT.lcp, 2023)

    # data = model.combine(BC1_base, BC1, BC2_base, BC2, CI_base, CI, PSI_base, PSI, AI_base, AI, LCT_base, LCT)
    names = ['baseCalc1', 'baseCalc2', 'coreInvestments', 'perStudentInvestments',
             'additionalInvestments', 'localCapacityTarget']
    data = combined
    writer = pd.ExcelWriter('EBFCalculationData.xlsx')
    for idx,elem in enumerate(data):
        elem.to_excel(writer, sheet_name=names[idx])
    writer.save()
    
    return dcc.send_file('EBFCalculationData.xlsx')

# Body Layout Object
body = dbc.Row([
    ## User adjustment inputs
    dbc.Col(md=3, children=[
        classSizeInput,
        html.Br(), html.Br(), html.Br(),
        ]),
    # Graphing pane
    dbc.Col(children=[
        graphPane,
        html.Br(), html.Br(), html.Br()])
    ])

#### App Layout ########################################################
app.layout = dbc.Container(fluid=True, children=[
    html.H1("EBF Simulator", id="nav-pills"),
    navbar,
    html.Br(),html.Br(),html.Br(),
    body
    ])

app.run(host='127.0.0.1', port='8050', proxy=None, debug=True)
# if __name__ == '__main__':
#     app.run_server(host="0.0.0.0", port="8050")





























