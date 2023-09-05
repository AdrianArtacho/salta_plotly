""" The idea of this script is to generate a normal
    distribution from the beginning/end points (aka. cuts)
    and display a kde within a larger value space (aka. pseudo-timeline)
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.ticker as ticker
import plotly.graph_objects as go
from scipy.stats import norm
import statistics
import json

def main(gen_filename):
    ##---- PARAMETERS (default)
    pseudotime_left = 10
    pseudotime_right = 20
    # min_definition = 0.1
    # pseudotime_min = 5.0
    # pseudotime_max = 40.0
    ##------------------------------------------------------

    ##---- Read parameters from a JSON file onto a dictionary
    print("Reading parameters from", 'OUTPUT/'+ gen_filename + '_json.json', "...")
    with open('OUTPUT/'+gen_filename + '_json.json', 'r') as f:
        input_json = json.load(f)

    # print(type(input_json))
    # input_data = json.loads(input_json)
    # print(json.dumps(input_json, indent = 4, sort_keys=True))   # pretty print JSON

    ##---- Parse dictionary onto PARAMETERS (global)
    min_definition = input_json['min_definition']
    pseudotime_min = input_json['time_range'][0]
    pseudotime_max = input_json['time_range'][1]

    # exit()
    ##---- Parsing non-global parameters
    dict_features = []  # just the names of the fealures, in a list
    for i in input_json['feat_list'].keys():
        dict_features.append(i)

    print("Available features:", dict_features)    # list with all the features'keys

    # exit()
    def generate_csv(csv_name, feature_values_list, min_definition, pseudotime_min, pseudotime_max):

        x_ctxt_min = np.array([pseudotime_min])
        y_ctxt_min = np.array([0])
        df_min = pd.DataFrame(
            {
                'x_axis': x_ctxt_min,
                'y_axis': y_ctxt_min,
                'feature': csv_name, 
                'tuple': 'lower_limit'
            }
        )
        # print(df_min)
        df_all = [df_min]
        
        for val in feature_values_list:
            # print(val)
            pseudotime_left = val[0]
            pseudotime_right = val[1]

            ##---- Plot between -10 and 10 with .001 steps.
            x_axis = np.arange(pseudotime_left, pseudotime_right, min_definition)

            ##---- Calculating mean and standard deviation, asuming a standard normal distribution
            mean = statistics.mean(x_axis)
            sd = statistics.stdev(x_axis)

            ##---- Generating y_axis values, described by the mean and the standard deviation
            y_axis = norm.pdf(x_axis, mean, sd)
            # print("type?", type(y_axis))
            # y_axis_rounded = np.around(y_axis,2)

            df_val = pd.DataFrame(
                {
                    'x_axis': x_axis,
                    'y_axis': y_axis,
                    'feature': csv_name, 
                    'tuple': str(int(pseudotime_left))+'-'+str(int(pseudotime_right))
                }
            )
            df_all.append(df_val)

        # print(df_all)
        x_ctxt_max = np.array([pseudotime_max])
        y_ctxt_max = np.array([0])
        df_max = pd.DataFrame(
            {
                'x_axis': x_ctxt_max,
                'y_axis': y_ctxt_max,
                'feature': csv_name, 
                'tuple': 'higher_limit'
            }
        )
        # print(df_max)
        df_all.append(df_max)

        concat_dataframes = pd.concat(df_all)
        print("Done appending", len(df_all), "dataframes.")
        # print(concat_dataframes)
        
        concat_dataframes.to_csv('OUTPUT/'+gen_filename+'-'+csv_name+'.csv', index=False)


    for i in dict_features:
        print("Processing data from feature:", i)
        feature_values_list = input_json['feat_list'][i]  # E.g. '7f'
        generate_csv(i, feature_values_list, min_definition, pseudotime_min, pseudotime_max)

    # exit()
    ##---- merge all CSV files (all features in one CSV file)
    df_prior = pd.DataFrame(columns = ['x_axis', 'y_axis', 'feature', 'tuple'])  # empty dataframe to prepare the merging

    for i in dict_features:
        df_added = pd.read_csv('OUTPUT/'+gen_filename + '-' + i + '.csv')
        frames_to_merge = [df_prior, df_added]
        df_merged = pd.concat(frames_to_merge)
            # print('df_merged:')
            # print(df_merged)
        df_prior = df_merged    # Now the merged frame is the new 'prior'

    df_prior.to_csv('OUTPUT/'+gen_filename + '.csv', index=False)
    print("Merged CSV saved as", gen_filename + '.csv')

if __name__ == "__main__":
    main()