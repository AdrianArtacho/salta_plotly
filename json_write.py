import json

#---- default variables
# gen_filename = 'test'
#---------------------

def main(gen_filename, time_minmax, pseudotime):
    # print(pseudotime[1][1][0][1])
    # exit()
    feat_name = pseudotime[0][0]    #'dummy'
    feat_data = {'pseudotime_left':pseudotime[0][1][0][0], 'pseudotime_right': pseudotime[0][1][0][1]}
    print("feat_name:", feat_name, "feat_data", feat_data)
    # exit()
    feat_name2 = pseudotime[1][0]   #'niner'
    feat_data2 = {'pseudotime_left':pseudotime[1][1][0][0], 'pseudotime_right':pseudotime[1][1][0][1]}
    print("feat_name2", feat_name2, "feat_data2", feat_data2)
    # exit()
    ##---- Later, I could set a loop to add all features to the 'feat_list'
    # feat_list = {feat_name:feat_data} 
    feat_list = {feat_name:feat_data, feat_name2:feat_data2} 

    ##---- Global variables
    gen_filename = gen_filename
    pseudotime_min = time_minmax[0]
    pseudotime_max = time_minmax[1]
    min_definition = 0.1

    ##---- building dictionary
    data = {}
    data['gen_filename'] = gen_filename
    data['time_range'] = (pseudotime_min, pseudotime_max)
    # data['pseudotime_max'] = pseudotime_max
    data['min_definition'] = min_definition
    data['feat_list'] = feat_list
    json_data = json.dumps(data)

    print(json_data)

    ##---- writing data to a file:
    with open(gen_filename + '_json.json', 'w') as f:
        json.dump(json_data, f)


if __name__ == "__main__":
    main()