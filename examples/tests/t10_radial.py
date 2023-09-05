## Following instructions from:
## https://towardsdatascience.com/8-visualizations-with-python-to-handle-multiple-time-series-data-19b5b2e66dd0

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go

from PIL import Image
def get_collage(cols_n, rows_n, width, height, input_sname, save_name):
    c_width = width//cols_n
    c_height = height//rows_n
    size = c_width, c_height
    new_im = Image.new('RGB', (width, height))
    ims = []
    for p in input_sname:
        im = Image.open(p)
        im.thumbnail(size)
        ims.append(im)
    i, x, y = 0,0,0
    for col in range(cols_n):
        for row in range(rows_n):
            print(i, x, y)
            new_im.paste(ims[i], (x, y))
            i += 1
            y += c_height
        x += c_width
        y = 0
    new_im.save(save_name)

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


df_19 = df_monthly[df_monthly['Year']=='2019']


    ## Define a function to create a Circular Bar plot

    # max_val = max(df_19['PM2.5'])*1.001        #set max value
    # pal = list(sns.color_palette(palette='YlOrRd', n_colors=len(list_district)).as_hex())

    # def circular_bar(input_df, column_name, title):
    #     plt.gcf().set_size_inches(12, 12)
    #     ax = plt.subplot(projection='polar')
    #     input_df.reset_index(inplace=True, drop=True)
    #     for i in range(len(input_df)):
    #         ax.barh(i, input_df[column_name][i]*2*np.pi/max_val, label=input_df['District'][i], color=pal[i])

    #     ax.set_theta_zero_location('N')
    #     ax.set_theta_direction(1)
    #     ax.set_rlabel_position(0)
    #     ax.set_thetagrids([], labels=[])
    #     ax.set_rgrids(range(len(input_df)), labels= input_df['District'])

    #     ax = plt.subplot(projection='polar')
    #     plt.title("Average PM2.5 // " + title)
    #     return ax

    # ## Apply the function

list_month19 = list(set(df_19['Month']))
list_YM19 = list(set(df_19['YM']))
list_YM19.sort()
listdf_monthly19 = [df_19[df_19['Month']==str(i)] for i in list_month19]

    # keep_sname = []
    # order = range(len(listdf_monthly19))
    # for i in order:
    #     circular_bar(listdf_monthly19[i],'PM2.5', list_YM19[i])
    #     keep_sname.append('cir_bar/cir_bar_' + str(i) + '.png')
    #     plt.savefig('cir_bar/cir_bar_' + str(i) + '.png')

    # get_collage(3, 4, 2592, 3456, keep_sname, 'cir_bar/Collage_cir_bar.jpg')


## Radial Plot is based on bar charts that use polar coordinates instead of cartesian coordinates

#set color palette, lower and max values 
pal = list(sns.color_palette(palette='CMRmap_r', n_colors=len(list_district)).as_hex())
lowerLimit = 0
max_v = df_19['PM2.5'].max()

def radial_plot(input_df, column_name, title):
    input_df.reset_index(inplace=True, drop=True)
    plt.figure(figsize=(12,12))
    ax = plt.subplot(111, polar=True)
    plt.axis()
    
    heights = input_df[column_name]
    width = 2*np.pi / len(input_df.index)

    indexes = list(range(1, len(input_df.index)+1))
    angles = [element * width for element in indexes]

    bars = ax.bar(x=angles, height=heights, width=width, bottom=lowerLimit,
                  linewidth=1, edgecolor="white", color=pal)
    
    labelPadding = 2

    for bar, angle, height, label in zip(bars, angles, heights, list_district):
        rotation = np.rad2deg(angle)
        alignment = ""
      
        if angle >= np.pi/2 and angle < 3*np.pi/2:
            alignment = "right"
            rotation = rotation + 180
        else: 
            alignment = "left"

        ax.text(x=angle, y=lowerLimit + bar.get_height() + labelPadding,
                s=label, ha=alignment, va='center', rotation=rotation, 
                rotation_mode="anchor")
    
        ax.set_thetagrids([], labels=[])
        plt.title("Average PM2.5 // " + title)
    return ax

## Apply the function

keep_sname = []
order = range(len(listdf_monthly19))

for i in order:
    radial_plot(listdf_monthly19[i], 'PM2.5', list_YM19[i])
    keep_sname.append('charts/rad_bar/rad_bar_' + str(i) + '.png')
    plt.savefig('charts/rad_bar/rad_bar_' + str(i) + '.png')
    # plt.show()

### to create a fit photo collage: 
# width = number of columns * figure size // height = number of rows * figure size  

get_collage(3, 4, 2592, 3456, keep_sname, 'charts/rad_bar/Collage_rad_bar.png')