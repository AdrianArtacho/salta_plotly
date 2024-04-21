import json
import PySimpleGUI as sg
import random
import gui_abstractions.gui_menu as gui_menu
 
# All derivative files will carry this string at the beginning of their name
import projectname
featureset_name = projectname.main()
# print(featureset_name)
if featureset_name == None:
    #---- default set name
    gen_filename = 'exp_test'
else:
    gen_filename = featureset_name
print("Project:", '['+gen_filename+'].')
# exit()

#----- Not sure about the best combination for a nice and accurate plot...
multiplication_factor = 10 # 1 = seconds; 1000 =  milllisecods
decimal_points = 1
min_definition = 0.1

def frame_to_seconds(frame_number):
    framerate = exchange_json['framerate']
    result = int(frame_number * multiplication_factor * 10**decimal_points / framerate) / 10**decimal_points
    return result


#---------- Select path for INPUT files
input_path_options = ['INPUT/', '../../../comparesegments/json',
                      '../comparesegments/json']
input_path = gui_menu.main(input_path_options, 
                           "Choose where to look for input files", 
                           "Input Path", 
                           default_option=0, 
                           font=('Arial Bold', 14))
print("Input path is:", input_path)

#--------------------- Load one or more files
files = sg.popup_get_file('Browse to select one or more files', multiple_files=True, initial_folder=input_path)
files_list = files.split(';')

print("Amount of features (input values) loaded is:", len(files_list))

#--- Opening exchange JSON files

featuredict = {} # Empty dictionary
highest_frames = set()

# print("files_list:", files_list)
# exit()

for file in files_list:
    print(file)

    f = open(file)
    exchange_json = json.load(f) # returns JSON object as a dictionary
    highest_frames.add(exchange_json['highest_frame'])
    defining_string = exchange_json['source'].split('_')[-1]
    exchange_tuples = exchange_json['tuples']   
    print("Feature:", defining_string, "("+str(len(exchange_tuples)) + " value pairs)")

    tuples_list = []

    for value_pair in exchange_tuples:
        tupitem = tuple(map(frame_to_seconds, value_pair))
        tuples_list.append(tupitem)

    relweight_norm = exchange_json['relnorm']

    featuredict[defining_string] = {
        'tuples_list': tuples_list,
        # 'weight': random.uniform(0, 1)  # At this point I am adding random weights for testing
        # 'weight': 1  # At this point I am adding random weights for testing
        'weight': relweight_norm
    }

#---------------------------------

if len(highest_frames) != 1:
    print("There is a discrepancy in the number of frames!!", highest_frames)
    exit()

max_frame = next(iter(highest_frames))
time_minmax = (frame_to_seconds(0), frame_to_seconds(max_frame))

## REORDERING FEATURES ACCORDING TO 'relnorm' (relative weight, normalizes) FORM LARGEST TO SMALLEST
# print("featuredict:", featuredict)

def reorder_dict_entries(dictionary):
    sorted_entries = sorted(dictionary.items(), key=lambda x: x[1]['weight'], reverse=True)
    ordered_dict = {key: value for key, value in sorted_entries}
    return ordered_dict

reordered_featuredict = reorder_dict_entries(featuredict)

# print("reordered_keys:", reordered_featuredict)
# exit()

## CREATE FOLDER FOR THE FILES (within /OUTPUT)
import create_folder
create_folder.main(gen_filename, output_folder="OUTPUT")
# exit()

import json_write
json_write.main(gen_filename, time_minmax, reordered_featuredict, min_definition)

import generate_csv
generate_csv.main(gen_filename)
# exit()

import ridgeplot
ridgeplot.main(gen_filename)

import weightgraph
weightgraph.main(gen_filename)