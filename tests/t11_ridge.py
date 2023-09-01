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
# list_YM19 = list(set(df_19['YM']))
# list_YM19.sort()
# listdf_monthly19 = [df_19[df_19['Month']==str(i)] for i in list_month19]

    # keep_sname = []
    # order = range(len(listdf_monthly19))
    # for i in order:
    #     circular_bar(listdf_monthly19[i],'PM2.5', list_YM19[i])
    #     keep_sname.append('cir_bar/cir_bar_' + str(i) + '.png')
    #     plt.savefig('cir_bar/cir_bar_' + str(i) + '.png')

    # get_collage(3, 4, 2592, 3456, keep_sname, 'cir_bar/Collage_cir_bar.jpg')


## Radial Plot is based on bar charts that use polar coordinates instead of cartesian coordinates

    #set color palette, lower and max values 
    # pal = list(sns.color_palette(palette='CMRmap_r', n_colors=len(list_district)).as_hex())
    # lowerLimit = 0
    # max_v = df_19['PM2.5'].max()

    # def radial_plot(input_df, column_name, title):
    #     input_df.reset_index(inplace=True, drop=True)
    #     plt.figure(figsize=(12,12))
    #     ax = plt.subplot(111, polar=True)
    #     plt.axis()
        
    #     heights = input_df[column_name]
    #     width = 2*np.pi / len(input_df.index)

    #     indexes = list(range(1, len(input_df.index)+1))
    #     angles = [element * width for element in indexes]

    #     bars = ax.bar(x=angles, height=heights, width=width, bottom=lowerLimit,
    #                   linewidth=1, edgecolor="white", color=pal)
        
    #     labelPadding = 2

    #     for bar, angle, height, label in zip(bars, angles, heights, list_district):
    #         rotation = np.rad2deg(angle)
    #         alignment = ""
        
    #         if angle >= np.pi/2 and angle < 3*np.pi/2:
    #             alignment = "right"
    #             rotation = rotation + 180
    #         else: 
    #             alignment = "left"

    #         ax.text(x=angle, y=lowerLimit + bar.get_height() + labelPadding,
    #                 s=label, ha=alignment, va='center', rotation=rotation, 
    #                 rotation_mode="anchor")
        
    #         ax.set_thetagrids([], labels=[])
    #         plt.title("Average PM2.5 // " + title)
    #     return ax

## Apply the function

    # keep_sname = []
    # order = range(len(listdf_monthly19))

    # for i in order:
    #     radial_plot(listdf_monthly19[i], 'PM2.5', list_YM19[i])
    #     keep_sname.append('charts/rad_bar/rad_bar_' + str(i) + '.png')
    #     plt.savefig('charts/rad_bar/rad_bar_' + str(i) + '.png')
    #     # plt.show()

    # get_collage(3, 4, 2592, 3456, keep_sname, 'charts/rad_bar/Collage_rad_bar.png')

## Define a function for creating the Ridge plot

#change color scale for 12 months
pal = list(sns.color_palette(palette='viridis', n_colors=len(list_month19)).as_hex())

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
    g.set(yticks=[], ylabel="", xlabel= title + ' PM2.5')
    g.despine(bottom=True, left=True)

    return g

## Apply the function

#use hourly data
df_hour19 = df[df['Year']=='2019'] 
df_hd19 = [df_hour19[df_hour19['District']==i] for i in list_district]

keep_sname = []
order = range(len(list_district))
for i in order:
    kde_ridge(df_hd19[i], 'PM2.5', 'YM', list_district[i])
    keep_sname.append('charts/kde/kde_' + str(i) + '.png')
    plt.savefig('charts/kde/kde_' + str(i) + '.png')
    # plt.show()

# to create a fit photo collage: 
# width = number of columns * figure size // height = number of rows * figure size  

get_collage(5, 5, 3510, 2805, keep_sname, 'charts/kde/Collage_kde_ridge.jpg')