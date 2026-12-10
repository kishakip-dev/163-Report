'''
Kisha Kiprop
CSE 163
This file is to test if salary_vs_cost creates a new column labeled 'ratio'
and seven_number_summary correctly calculates the minimum, median, and mean 
of the cost_yr column.
'''

import pandas as pd
from project_report_code import salary_vs_cost, seven_number_summary

data = pd.read_excel('test.xlsx')

salary_vs_cost(data)
assert data['ratio'] is not None

salary_summary = seven_number_summary(data, 'cost_yr')
assert salary_summary['minimum'] == 5
assert salary_summary['median'] == 11.0
assert salary_summary['mean'] == 10.0

