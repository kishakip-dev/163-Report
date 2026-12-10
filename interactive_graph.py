'''
Kisha Kiprop
CSE 163
Creates an interactive visualization for the 
California Food Affordability dataset for the
average cost per year by county.
'''

import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

data = pd.read_excel('data.xls')
counties_combined = data.groupby('county_name')['cost_yr'].mean().reset_index()
print(counties_combined)

fig = px.histogram(counties_combined,
                   x='county_name',
                   y='cost_yr',
                   title='Average Cost per Year by County',
                   labels={'county_name': 'County Name', 'cost_yr': 'Average Cost per Year'},
                   height=600)
fig.write_html('average_cost_per_year_by_county.html')
