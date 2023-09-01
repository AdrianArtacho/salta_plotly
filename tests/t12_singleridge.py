import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go

df = pd.read_csv('../AirPollutionSeoul/Measurement_summary.csv')

list_scode = list(set(df['Station code']))


## Names will be exacted from the ‘Address’ column to create the ‘District’ column
list_add = list(df['Address'])
District = [i.split(', ')[2] for i in list_add]
df['District'] = District

    # print(df.head())
    # print(df.info())

    # exit()

## Create a list with the 25 district names for use later.
list_district = list(set(District))
    # print(list_district)

print(df['Measurement date'].head())

    # exit()

## Prepare another three columns, YM(Year-Month), Year, and Month 
# to apply with some graphs. For easier visualizing, 
# we will group them into average monthly DataFrame.

list_YM = [i.split(" ")[0][:-3] for i in  list(df['Measurement date'])]
    # print(list_YM)

list_Year = [i.split(" ")[0][0:4] for i in  list(df['Measurement date'])]
    # print(list_Year)

list_Month = [i.split(" ")[0][5:7] for i in  list(df['Measurement date'])]
    # print(list_Month)
    # exit()

df['YM'] = list_YM
    # print(df['YM'].head())
    # exit()

df['Year'] = list_Year
    # print(df['Year'].head())

df['Month'] = list_Month
    # print(df['Month'].head())

    # print(df.head())
    # exit()


# #create a monthly dataframe
# df_monthly = df.groupby(['Station code', 'District', 'YM', 'Year', 'Month']).mean()
df_monthly = df.groupby(['Station code', 'District', 'YM', 'Year', 'Month']).mean(numeric_only=True)
print(df_monthly.head())

df_monthly = df_monthly[['SO2', 'NO2', 'O3', 'CO', 'PM10', 'PM2.5']].reset_index()
print(df_monthly.head())
print(df_monthly.info())

    # exit()

df_19 = df_monthly[df_monthly['Year']=='2019']

print(df_19.head())
print(df_19.info())

    # exit()

list_month19 = list(set(df_19['Month']))
print(list_month19)
    # exit()

#change color scale for 12 months
pal = list(sns.color_palette(palette='viridis', n_colors=len(list_month19)).as_hex())
    # print(pal)
    # exit()



## Apply the function

#use hourly data
df_hour19 = df[df['Year']=='2019'] 
    # print(df_hour19)
    # exit()

list_district = ["Jongno-gu"]

df_hd19 = [df_hour19[df_hour19['District']==i] for i in list_district]
print(list_district[0])
print(df_hd19[0].head())
print(df_hd19[0].info())
    # exit()

df_mwe = df_hd19[0]
df_mwe = df_mwe.reset_index()
df_mwe = df_mwe.drop(columns=['Address',
                              'index',  #  removes old indexes
                              'Measurement date',
                              'Latitude',
                              'Longitude',
                              'SO2',
                              'NO2',
                              'O3',
                              'CO',
                              'PM10',
                            #   'PM2.5',
                              'District',
                            #   'YM',
                              'Year',
                              'Month',
                              'Station code'])
df_mwe = df_mwe.rename(columns={'PM2.5': 'values', 'YM': 'feature'})
df_mwe = df_mwe.replace(['2019-01', 
                         '2019-02',
                         '2019-03',
                         '2019-04',
                         '2019-05',
                         '2019-06',
                         '2019-07',
                         '2019-08',
                         '2019-09',
                         '2019-10',
                         '2019-11',
                         '2019-12'], 
                         ['f01',
                          'f02',
                          'f03',
                          'f04',
                          'f05',
                          'f06',
                          'f07',
                          'f08',
                          'f09',
                          'f10',
                          'f11',
                          'f12'])


df_mwe.to_csv('t12-mwe.csv')

df_ridge = pd.read_csv('t12-mwe.csv')

def kde_ridge(df_input, col_name, time, title):
    sns.set_theme(style="white", rc={"axes.facecolor": (0, 0, 0, 0)})

    # Initialize the FacetGrid object
    g = sns.FacetGrid(df_input, row= time, hue=time, aspect=15, height=0.65, palette=pal)

    # Draw the densities in a few steps
    g.map(sns.kdeplot, col_name,
          bw_adjust=.5, clip_on=False,fill=True, alpha=1, linewidth=1.5)

    g.map(sns.kdeplot, col_name, clip_on=False, color="w", lw=2, bw_adjust=.5)

    # passing color=None to refline() uses the hue mapping
    g.map(plt.axhline, y=0, linewidth=2, linestyle="-", color=None, clip_on=False)
    
    def label(x, color, label):
        ax = plt.gca()
        ax.text(0, .2, label, fontweight="bold", color=color,ha="left", va="center", transform=ax.transAxes)
    
    g.map(label, time)

    # Set the subplots to overlap
    g.fig.subplots_adjust(hspace=-.25)

    # Remove axes details that don't play well with overlap
    g.set_titles("")
    g.set(yticks=[], ylabel="", xlabel= title)
    g.despine(bottom=True, left=True)

    return g

    
kde_ridge(df_ridge, 'values', 'feature', "Awesome Title")
plt.savefig('t12-mwe' + '.png')
plt.show()
