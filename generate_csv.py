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

def main(gen_filename):
    ##---- PARAMETERS (default)
    pseudotime_left = 10
    pseudotime_right = 20
    min_definition = 0.1
    # gen_filename = 'generated'
    pseudotime_min = 5.0
    pseudotime_max = 40.0
    # feature = 'dummy'

    ##------------------------------------------------------

    ##---- Read parameters from a JSON file onto a dictionary
    with open(gen_filename + '_json.json', 'r') as f:
        input_json = json.load(f)

    input_data = json.loads(input_json)
    print(input_data)
    print(json.dumps(input_data, indent = 4, sort_keys=True))   # pretty print JSON
    # print(type(input_data))
    # exit()

    ##---- Parse dictionary onto PARAMETERS (global)
    min_definition = input_data['min_definition']
    gen_filename = input_data['gen_filename']
    pseudotime_min = input_data['pseudotime_min']
    pseudotime_max = input_data['pseudotime_max']

    ##---- Parsing non-global parameters
    dict_features = []
    for i in input_data['feat_list'].keys():
        dict_features.append(i)

    print(dict_features)    # list with all the features'keys



    def generate_csv(csv_name, pseudotime_left, pseudotime_right, min_definition, pseudotime_min, pseudotime_max):
        ##---- Plot between -10 and 10 with .001 steps.
        x_axis = np.arange(pseudotime_left, pseudotime_right, min_definition)
        # print(x_axis)
        # print(x_axis.size)
            # exit()

        ##---- Calculating mean and standard deviation, asuming a standard normal distribution
        mean = statistics.mean(x_axis)
        sd = statistics.stdev(x_axis)
        # print(mean)
        # print(sd)

        ##---- Generating y_axis values, described by the mean and the standard deviation
        y_axis = norm.pdf(x_axis, mean, sd)

        x_ctxt_min = np.array([pseudotime_min])
        x_ctxt_max = np.array([pseudotime_max])
        x_axis_ctxt = np.concatenate((x_ctxt_min, x_axis, x_ctxt_max))

        y_ctxt_min = np.array([0])
        y_ctxt_max = np.array([0])
        y_axis_ctxt = np.concatenate((y_ctxt_min, y_axis, y_ctxt_max))

        ##---- Create dataframe from x_values and y_values
        normal_values = {'x_axis': x_axis_ctxt, 'y_axis': y_axis_ctxt, 'feature': csv_name}
        df_normal = pd.DataFrame(normal_values)

        ##---- plotting normal distribution
        # plt.plot(x_axis, y_axis)
        # plt.show()

        ##---- Save to CSV
        df_normal.to_csv(gen_filename+'-'+csv_name+'.csv', index=False)


    for i in dict_features:
        print("Processing data from feature:", i)
        feature_specific_dict = input_data['feat_list'][i]
        # print(feature_specific_dict)
        pseudotime_left = feature_specific_dict['pseudotime_left']
        # print('pseudotime_left', pseudotime_left)
        pseudotime_right = feature_specific_dict['pseudotime_right']
        # print('pseudotime_right', pseudotime_right)
        
        generate_csv(i, pseudotime_left, pseudotime_right, min_definition, pseudotime_min, pseudotime_max)


    ##---- merge all CSV files (all features in one CSV file)
    df_prior = pd.DataFrame(columns = ['x_axis', 'y_axis', 'feature'])  # empty dataframe to fo the merging

    for i in dict_features:
        df_added = pd.read_csv(gen_filename + '-' + i + '.csv')
        frames_to_merge = [df_prior, df_added]
        df_merged = pd.concat(frames_to_merge)
            # print('df_merged:')
            # print(df_merged)
        df_prior = df_merged    # Now the merged frame is the new 'prior'

    df_prior.to_csv(gen_filename + '.csv', index=False)
    print("Merged CSV saved as", gen_filename + '.csv')

if __name__ == "__main__":
    main()