import json
import PySimpleGUI as sg

#---- default variables
gen_filename = 'test'   # All derivative files will carry this string at the beginning of their name
print("Project:", '['+gen_filename+'].')

#----- Not sure about the best combination for a nice and accurate plot...
multiplication_factor = 1000 # 1 = seconds; 1000 =  milllisecods
decimal_points = 1
min_definition = 0.1

def frame_to_seconds(frame_number):
    framerate = exchange_json['framerate']
    result = int(frame_number * multiplication_factor * 10**decimal_points / framerate) / 10**decimal_points
    return result



#--------------------- Load one or more files
files = sg.popup_get_file('Browse to select one or more files', multiple_files=True, initial_folder='INPUT/')
files_list = files.split(';')

print("Amount of features (input values) loaded is:", len(files_list))

# import gui_abstractions.gui_choosefile as gui_choosefile
# output = gui_choosefile.main(['Choose exchange JSON file', 'INPUT/', 'json'])

#--- Opening exchange JSON files

featuredict = {} # Empty dictionary
highest_frames = set()

for file in files_list:
    print(file)

    # exit()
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

    featuredict[defining_string] = tuples_list

#---------------------------------

if len(highest_frames) != 1:
    print("There is a discrepancy in the number of frames!!", highest_frames)
    exit()

max_frame = next(iter(highest_frames))
# print(max_frame)
# print(int(highest_frames))
time_minmax = (frame_to_seconds(0), frame_to_seconds(max_frame))

# exit()
import json_write
json_write.main(gen_filename, time_minmax, featuredict, min_definition)

# exit()
import generate_csv
generate_csv.main(gen_filename)

# exit()

import ridgeplot
ridgeplot.main(gen_filename)