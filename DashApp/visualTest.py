# -*- coding: utf-8 -*-
"""
Created on Mon Sep 18 15:53:35 2023

@author: Micaelan Valesky
"""

import pandas as pd
import plotly.graph_objects as go
import OOPmodel as model
import plotly.express as px
import plotly.io as pio
pio.renderers.default='browser'


controlVar = model.controlvar(model.cvdfdict)
coreInvest = model.coreInvestments(controlVar, model.sourcedf)

test = coreInvest.CTcost.iloc[0:10,:]
fig = px.histogram(test, x='distname_x_x', y='coreteacher')
fig.show()











