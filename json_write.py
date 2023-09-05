""" Writes a NOTATION json file,
    which carries all the info about the graphic.

Args:
    gen_filename (str): identifies the files related
    time_minmax (tuple): range of the plot
    pseudotimes (list): inside this lists are tuples with the following structure: 
        E.g. ("sublist name", [(23, 67), (78, 98), etc.])
    min_definition (float): minimal definition, to generate the normal distributions

Returns:
    str: the path of the file chosen
"""

import json

def main(gen_filename, time_minmax, feat_list, min_definition):
    ##---- building dictionary
    data = {}
    data['gen_filename'] = gen_filename
    data['time_range'] = (time_minmax[0], time_minmax[1])
    # data['pseudotime_max'] = pseudotime_max
    data['min_definition'] = min_definition
    data['feat_list'] = feat_list
    # json_data = json.dumps(data)
    # print(json_data)

    with open('OUTPUT/'+gen_filename + '_json.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, sort_keys = True, indent=4)
    print("Notation saved as", gen_filename + '_json.json')


if __name__ == "__main__":
    main()