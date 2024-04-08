""" The idea of this script is to generate a normal
    distribution from the beginning/end points (aka. cuts)
    and display a kde within a larger value space (aka. pseudo-timeline)
"""

import numpy as np
import pandas as pd
from scipy.stats import norm
import statistics
import json

def main(gen_filename):

    ##---- Read parameters from a JSON file onto a dictionary
    print("Reading parameters from", 'OUTPUT/'+gen_filename+"/"+gen_filename + '_json.json', "...")
    with open('OUTPUT/'+gen_filename+"/"+gen_filename + '_json.json', 'r') as f:
        input_json = json.load(f)

    ##---- Parse dictionary onto PARAMETERS (global)
    min_definition = input_json['min_definition']
    pseudotime_min = input_json['time_range'][0]
    pseudotime_max = input_json['time_range'][1]

    ##---- Parsing non-global parameters
    dict_features = []  # just the names of the features, in a list
    for i in input_json['featuredict'].keys():
        dict_features.append(i)

    print("Available features:", dict_features)    # list with all the features'keys

    def generate_csv(csv_name, feature_values_list, min_definition, pseudotime_min, pseudotime_max, weight):
        
        # create np array fro the lower limit (zero)
        x_ctxt_min = np.array([pseudotime_min])
        y_ctxt_min = np.array([0])
        df_min = pd.DataFrame(
            {
                'x_axis': x_ctxt_min,
                'y_axis': y_ctxt_min,
                'feature': csv_name, 
                'tuples': 'lower_limit'
            }
        )
        df_all = [df_min]   # We'll use this llist to add arrays, starting with the lower limit (zero)
        
        # Create np arrays for each of the value pairs
        for val in feature_values_list:
            pseudotime_left = val[0]
            pseudotime_right = val[1]

            ##---- Plot between pseudotime values, with a defined minimal definition (e.g. 0.01 steps)
            x_axis = np.arange(pseudotime_left, pseudotime_right, min_definition)

            ##---- Calculating mean and standard deviation, asuming a standard normal distribution
            mean = statistics.mean(x_axis)
            sd = statistics.stdev(x_axis)

            ##---- Generating y_axis values, described by the mean and the standard deviation
            y_axis = norm.pdf(x_axis, mean, sd)

            df_val = pd.DataFrame(
                {
                    'x_axis': x_axis,
                    'y_axis': y_axis,
                    'feature': csv_name, 
                    'tuples': str(int(pseudotime_left))+'-'+str(int(pseudotime_right))   # for reference
                }
            )
            df_all.append(df_val)   # Add newly created array to the list

        # Finally create a np array for the upper limit of the plot
        x_ctxt_max = np.array([pseudotime_max])
        y_ctxt_max = np.array([0])
        df_max = pd.DataFrame(
            {
                'x_axis': x_ctxt_max,
                'y_axis': y_ctxt_max,
                'feature': csv_name, 
                'tuples': 'higher_limit'
            }
        )
        df_all.append(df_max)

        concat_dataframes = pd.concat(df_all)
        print("Done appending", len(df_all), "dataframes.")
        
        single_feature_path = 'OUTPUT/'+gen_filename+"/"+gen_filename+'-'+csv_name+'.csv'
        concat_dataframes.to_csv(single_feature_path, index=False)

        ## Add path to generated CSV file to json.json exchange file
        with open('OUTPUT/'+gen_filename+"/"+gen_filename + '_json.json', 'r') as json_file:
            json_data = json.load(json_file)

            json_data['featuredict'][csv_name]['path'] = single_feature_path
            # accidents = json_data['accidents']
            # for accident in accidents:
            #     accident['Turn'] = 'right'

        with open('OUTPUT/'+gen_filename+"/"+gen_filename + '_json.json', "w") as f:
            json.dump(json_data, f)


    for i in dict_features:
        print("Processing data from feature:", i)
        feature_info = input_json['featuredict'][i]  # E.g. '7f'
        feature_values_list = feature_info['tuples_list']
        feature_weight = feature_info['weight'] # E.g. 1. (un)
        generate_csv(i, feature_values_list, min_definition, pseudotime_min, pseudotime_max, feature_weight)

    ##---- merge all CSV files (all features in one CSV file)
    df_prior = pd.DataFrame(columns = ['x_axis', 'y_axis', 'feature', 'tuples'])  # empty dataframe to prepare the merging

    for i in dict_features:
        df_added = pd.read_csv('OUTPUT/'+gen_filename+"/"+gen_filename + '-' + i + '.csv')
        frames_to_merge = [df_prior, df_added]
        df_merged = pd.concat(frames_to_merge)

        df_prior = df_merged    # Now the merged frame is the new 'prior'

    df_prior.to_csv('OUTPUT/'+gen_filename+"/"+gen_filename + '.csv', index=False)
    print("Merged CSV saved as", gen_filename + '.csv')

if __name__ == "__main__":
    main()