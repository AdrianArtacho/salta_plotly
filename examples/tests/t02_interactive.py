## Following instructions from:
## https://towardsdatascience.com/8-visualizations-with-python-to-handle-multiple-time-series-data-19b5b2e66dd0

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go

df = pd.read_csv('../AirPollutionSeoul/Measurement_summary.csv')
    # print(df.head())
    # print(df.info())

## Check the number of distinct station codes
    # print(df['Station code'].nunique())

list_scode = list(set(df['Station code']))
    # print(list_scode)


## Names will be exacted from the ‘Address’ column to create the ‘District’ column
list_add = list(df['Address'])
District = [i.split(', ')[2] for i in list_add]
df['District'] = District

## Create a list with the 25 district names for use later.
list_district = list(set(District))
    # print(list_district)

    # print(df['Measurement date'].head())

## Prepare another three columns, YM(Year-Month), Year, and Month 
# to apply with some graphs. For easier visualizing, 
# we will group them into average monthly DataFrame.

list_YM = [i.split(" ")[0][:-3] for i in  list(df['Measurement date'])]
    # print(list_YM)

list_Year = [i.split(" ")[0][0:4] for i in  list(df['Measurement date'])]
    # print(list_Year)

list_Month = [i.split(" ")[0][5:7] for i in  list(df['Measurement date'])]
    # print(list_Month)


df['YM'] = list_YM
    # print(df['YM'].head())

df['Year'] = list_Year
    # print(df['Year'].head())

df['Month'] = list_Month
    # print(df['Month'].head())


# #create a monthly dataframe
# df_monthly = df.groupby(['Station code', 'District', 'YM', 'Year', 'Month']).mean()
df_monthly = df.groupby(['Station code', 'District', 'YM', 'Year', 'Month']).mean(numeric_only=True)
df_monthly = df_monthly[['SO2', 'NO2', 'O3', 'CO', 'PM10', 'PM2.5']].reset_index()

    # print(df_monthly.head())


## Now that everything is ready, let´s do the multiple time-series plot.
# sns.set_style('darkgrid')
# sns.set(rc={'figure.figsize':(14,8)})


# ax = sns.lineplot(data=df_monthly, x ='YM', y = 'PM2.5',
#                   hue='District', palette='viridis',
#                   legend='full', lw=3)


# ax.xaxis.set_major_locator(ticker.MultipleLocator(4))
# plt.legend(bbox_to_anchor=(1, 1))
# plt.ylabel('PM2.5 (µg/m3)')
# plt.xlabel('Year-Month')
# plt.show()

#extract color palette, the palette can be changed
pal = list(sns.color_palette(palette='viridis', n_colors=len(list_scode)).as_hex())


fig = go.Figure()
# exit()
for d,p in zip(list_district, pal):
    fig.add_trace(go.Scatter(x = df_monthly[df_monthly['District']==d]['YM'],
                             y = df_monthly[df_monthly['District']==d]['PM2.5'],
                             name = d,
                             line_color = p, 
                             fill=None))   #tozeroy 

# exit()
fig.show()