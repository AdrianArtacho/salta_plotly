import json
import PySimpleGUI as sg
import random
import gui.gui_menu_t as gui_menu
import gui.gui_browse_t as gui_browse
import def_string_t as def_string
import string_source_gui
import create_folder
import json_write
import generate_csv
import projectname
import ridgeplot
import weightgraph
import gui.gui_enterstring_t as gui_enterstring
import framerate_issue
 
# All derivative files will carry this string at the beginning of their name

# featureset_name = projectname.main()
featureset_name = gui_enterstring.main('All files generated down the line will share this descriptive string at the beginning or their names.', 
                                       'Enter the name of the feature set', 
                                       'Feature Set Name', 
                                    #    font=("Arial", 16), 
                                       default_text='exp?_pdps_?', 
                                       verbose=False)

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
established_framerate = 'None yet'

def frame_to_seconds(frame_number, 
                     established_framerate=established_framerate, 
                     verbose=True):

    if verbose:
        print("exchange_json:", exchange_json)
    
    framerate = exchange_json['framerate']
    
    if verbose:
        print("framerate:", framerate)

    framerate_confirmed, newly_established_framerate = framerate_issue.main(framerate, established_framerate)
    established_framerate = newly_established_framerate

    result = int(frame_number * multiplication_factor * 10**decimal_points / framerate_confirmed) / 10**decimal_points
    return result


#---------- Select path for INPUT files
input_path_options = ['INPUT/', 
                      '../comparesegments/json',
                      '../../../comparesegments/json']
input_path = gui_menu.main(input_path_options, 
                           "Choose where to look for input files", 
                           "Input Path", 
                           default_option=0, 
                           font=('Arial Bold', 14))
print("Input path is:", input_path)

# exit()
#--------------------- Load one or more files
large_font = ('Helvetica', 16)
# files = sg.popup_get_file('Browse to select one or more files', 
#                           multiple_files=True, 
#                           initial_folder=input_path, font=large_font)

files = gui_browse.main(params_title='Browse to select one or more files', 
                 params_initbrowser=input_path, 
                 params_extensions=('.json',), 
                 multiple_files=True,
                #  size='',   #Useless, here wor back-compatibility
                 verbose=False)

print(files)
# exit()
# files_list = files.split(';')
files_list = files

print("Amount of features (input values) loaded is:", len(files_list))
# exit()
#--- Opening exchange JSON files

featuredict = {} # Empty dictionary
highest_frames = set()

# print("files_list:", files_list)
# exit()

string_source_options = ("Extract Feature name from 'source' key in  the exchange JSON file",
                        "EXTRACT FEATURE NAME FROM FILE NAME")
numeric_from_1, user_choice = string_source_gui.main(preselected=1,
                                                     options=string_source_options,
                                                     verbose=False)



string_guess=[-3]

for file in files_list:
    print(file)

    f = open(file)
    exchange_json = json.load(f) # returns JSON object as a dictionary
    highest_frames.add(exchange_json['highest_frame'])
    
    if user_choice == string_source_options[0]:
        string_source = exchange_json['source']
    elif user_choice == string_source_options[1]:
        string_source = file
    
    concatenated_result, negative_indices, selected_parts = def_string.main(string_source, 
                                                                            string_guess=string_guess, 
                                                                            verbose=False)
    # defining_string = exchange_json['source'].split('_')[-1]
    defining_string = concatenated_result
    string_guess = negative_indices

    exchange_tuples = exchange_json['tuples']   
    print("Feature:", defining_string, "("+str(len(exchange_tuples)) + " value pairs)")

    tuples_list = []

    for value_pair in exchange_tuples:
        tupitem = tuple(map(frame_to_seconds, value_pair))
        tuples_list.append(tupitem)

    # Check for the key 'relnorm'
    if 'relnorm' not in exchange_json:
        print("relnorm = null")
        # print(exchange_json['relnorm'])
        relweight_norm = 0
    else:
        relweight_norm = exchange_json['relnorm']

    print("relweight_norm:", relweight_norm)

    featuredict[defining_string] = {
        'tuples_list': tuples_list,
        # 'weight': random.uniform(0, 1)  # At this point I am adding random weights for testing
        # 'weight': 1  # At this point I am adding random weights for testing
        'weight': relweight_norm
    }

# exit()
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

create_folder.main(gen_filename, output_folder="OUTPUT")
# exit()


json_write.main(gen_filename, time_minmax, reordered_featuredict, min_definition)


generate_csv.main(gen_filename)
# exit()


ridgeplot.main(gen_filename)


weightgraph.main(gen_filename)