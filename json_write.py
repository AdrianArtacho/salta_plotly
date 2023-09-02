import json

#---- default variables
# gen_filename = 'test'
#---------------------

def main(gen_filename):
    feat_name = 'dummy'
    feat_data = {'pseudotime_left':10, 'pseudotime_right':20}

    feat_name2 = 'niner'
    feat_data2 = {'pseudotime_left':9, 'pseudotime_right':29}

    ##---- Later, I could set a loop to add all features to the 'feat_list'
    # feat_list = {feat_name:feat_data} 
    feat_list = {feat_name:feat_data, feat_name2:feat_data2} 

    ##---- Global variables
    gen_filename = gen_filename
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
    with open(gen_filename + '_json.json', 'w') as f:
        json.dump(json_data, f)


if __name__ == "__main__":
    main()