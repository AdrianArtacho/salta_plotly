import json

#---- default variables
gen_filename = 'tsst'
definition_factor = 1000 # 1 = seconds; 1000 =  milllisecods
#---------------------
print("Project:", '['+gen_filename+'].', "Definition factor:", definition_factor)

import gui_abstractions.gui_choosefile as gui_choosefile
output = gui_choosefile.main(['Choose exchange JSON file',
                             '../../../comparesegments/json',
                             'json'])

#--- Opening exchange JSON file
f = open(output)
exchange_json = json.load(f) # returns JSON object as a dictionary

print(json.dumps(exchange_json, indent = 4, sort_keys=True))   # pretty print JSON

def frame_to_seconds(frame_number):
    framerate = exchange_json['framerate']
    result = frame_number / framerate
    return int(result * definition_factor)

#-------------------------------
print(exchange_json['tuples'][0])

tupitem1 = tuple(map(frame_to_seconds, exchange_json['tuples'][0]))
tupitem2 = tuple(map(frame_to_seconds, exchange_json['tuples'][1]))
print(tupitem1, tupitem2)
# exit()

featuple1 = ('dammy', [tupitem1])
print(featuple1)

featuple2 = ('noner', [tupitem2])
print(featuple2)

featlist = [featuple1, featuple2]
print("featlist:", featlist)
# exit()

#---------------------------------
import json_write
json_write.main(gen_filename, (frame_to_seconds(0), frame_to_seconds(8300)), featlist, definition_factor/1000)
#TODO - option to trim the beginning?

import generate_csv
generate_csv.main(gen_filename)
# exit()

import ridgeplot
ridgeplot.main(gen_filename)