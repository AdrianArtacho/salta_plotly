import json

feat_name = 'dummy'
feat_data = {'pseudotime_left':10, 'pseudotime_right':20}

##---- Later, I could set a loop to add all features to the 'feat_list'
feat_list = {feat_name:feat_data} # {'dummy1':88, 'dummy2':99}

##---- Global variables
gen_filename = 'test'
pseudotime_min = 5.0
pseudotime_max = 40.0
min_definition = 0.1

##---- building dictionary
data = {}
data['gen_filename'] = gen_filename
data['pseudotime_min'] = pseudotime_min
data['pseudotime_max'] = pseudotime_max
data['min_definition'] = min_definition
data['feat_list'] = feat_list
json_data = json.dumps(data)

print(json_data)

##---- writing data to a file:
# f = open(gen_filename+'.json', 'wb')
# f.write(data)
with open(gen_filename + '_json.json', 'w') as f:
    json.dump(json_data, f)