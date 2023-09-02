##---- The idea of this script is to generate a normal
##---- distribution from the beginning/end points (aka. cuts)
##---- and display a kde within a larger value space (aka. pseudo-timeline)

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go
from scipy.stats import norm
import statistics
import json

##---- PARAMETERS (default)
# pseudotime_left = 10
# pseudotime_right = 20
# min_definition = 0.1
gen_filename = 'generated'
# pseudotime_min = 5.0
# pseudotime_max = 40.0
# feature = 'dummy'

# ##------------------------------------------------------

# ##---- Read parameters from a JSON file onto a dictionary
# with open('test_json.json', 'r') as f:
#   input_json = json.load(f)

# input_data = json.loads(input_json)
# print(input_data)
# print(json.dumps(input_data, indent = 4, sort_keys=True))   # pretty print JSON
#     # print(type(input_data))
#     # exit()

# ##---- Parse dictionary onto PARAMETERS (global)
# min_definition = input_data['min_definition']
# gen_filename = input_data['gen_filename']
# pseudotime_min = input_data['pseudotime_min']
# pseudotime_max = input_data['pseudotime_max']

# ##---- Parsing non-global parameters
# dict_features = []
# for i in input_data['feat_list'].keys():
#     dict_features.append(i)

# print(dict_features)    # list with all the features'keys





# # dict_features = []
# # for i in input_data['feat_list'].values():
# #     dict_features.append(i)


# # feature = 'dummy'
# # 
# # pseudotime_left = 10
# # pseudotime_right = 20
# # exit()

# def generate_csv(csv_name, pseudotime_left, pseudotime_right, min_definition, pseudotime_min, pseudotime_max):
#     ##---- Plot between -10 and 10 with .001 steps.
#     x_axis = np.arange(pseudotime_left, pseudotime_right, min_definition)
#     # print(x_axis)
#     # print(x_axis.size)
#         # exit()

#     ##---- Calculating mean and standard deviation, asuming a standard normal distribution
#     mean = statistics.mean(x_axis)
#     sd = statistics.stdev(x_axis)
#     # print(mean)
#     # print(sd)

#     ##---- Generating y_axis values, described by the mean and the standard deviation
#     y_axis = norm.pdf(x_axis, mean, sd)

#     x_ctxt_min = np.array([pseudotime_min])
#     x_ctxt_max = np.array([pseudotime_max])
#     x_axis_ctxt = np.concatenate((x_ctxt_min, x_axis, x_ctxt_max))

#     y_ctxt_min = np.array([0])
#     y_ctxt_max = np.array([0])
#     y_axis_ctxt = np.concatenate((y_ctxt_min, y_axis, y_ctxt_max))

#     ##---- Create dataframe from x_values and y_values
#     normal_values = {'x_axis': x_axis_ctxt, 'y_axis': y_axis_ctxt, 'feature': feature}
#     df_normal = pd.DataFrame(normal_values)

#     ##---- plotting normal distribution
#     # plt.plot(x_axis, y_axis)
#     # plt.show()

#     ##---- Save to CSV
#     df_normal.to_csv(gen_filename+'-'+csv_name+'.csv', index=False)


# for i in dict_features:
#     print("Processing data from feature:", i)
#     feature_specific_dict = input_data['feat_list'][i]
#     # print(feature_specific_dict)
#     pseudotime_left = feature_specific_dict['pseudotime_left']
#     # print('pseudotime_left', pseudotime_left)
#     pseudotime_right = feature_specific_dict['pseudotime_right']
#     # print('pseudotime_right', pseudotime_right)
    
#     generate_csv(i, pseudotime_left, pseudotime_right, min_definition, pseudotime_min, pseudotime_max)


# ##---- merge all CSV files (all features in one CSV file)
# df_prior = pd.DataFrame(columns = ['x_axis', 'y_axis', 'feature'])  # empty dataframe to fo the merging

# for i in dict_features:
#     df_added = pd.read_csv(gen_filename + '-' + i + '.csv')
#     frames_to_merge = [df_prior, df_added]
#     df_merged = pd.concat(frames_to_merge)
#         # print('df_merged:')
#         # print(df_merged)
#     df_prior = df_merged    # Now the merged frame is the new 'prior'

# df_prior.to_csv(gen_filename + '.csv', index=False)


##---- From here on is the plotting part
df_ridge = pd.read_csv(gen_filename+'.csv')
# print("max value:", df_ridge['x_axis'].max())
# print("min value:", df_ridge['x_axis'].min())

#change color scale for each feature
list_features = list(set(df_ridge['feature']))
pal = list(sns.color_palette(palette='viridis', n_colors=len(list_features)).as_hex())

def kde_ridge(df_input, values_col, features_col, title):
    sns.set_theme(style="white", rc={"axes.facecolor": (0, 0, 0, 0)})

    # Initialize the FacetGrid object
    g = sns.FacetGrid(df_input, row= features_col, hue=features_col, aspect=15, height=0.65, palette=pal)

    # Draw the densities in a few steps
    g.map(sns.kdeplot, values_col,
          bw_adjust=.5, clip_on=False,fill=True, alpha=1, linewidth=1.5)

    g.map(sns.kdeplot, values_col, clip_on=False, color="w", lw=2, bw_adjust=.5)

    # passing color=None to refline() uses the hue mapping
    g.map(plt.axhline, y=0, linewidth=2, linestyle="-", color=None, clip_on=False)
    
    def label(x, color, label):
        ax = plt.gca()
        ax.text(0, .2, label, fontweight="bold", color=color,ha="left", va="center", transform=ax.transAxes)
    
    g.map(label, features_col)

    # Set the subplots to overlap
    g.fig.subplots_adjust(hspace=-.25)

    # Remove axes details that don't play well with overlap
    g.set_titles("")
    g.set(yticks=[], ylabel="", xlabel= title)
    g.despine(bottom=True, left=True)

    return g

    
kde_ridge(df_ridge, 'x_axis', 'feature', "Awesome Title")   # is it x_values or y_values?
plt.savefig(gen_filename + '.png')
plt.show()
