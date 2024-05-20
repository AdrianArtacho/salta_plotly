"""This script has two definitions, which store a value (save) or look it up (lookup)
from a json file stored in the folder guess/
"""


import os
import json

# def save(key, value, folder_path = 'guess', guessfile = 'lastguess.json', verbose=False):       # create_json_file
#     data = {key: value}
    
#     if not os.path.exists(folder_path):
#         os.makedirs(folder_path)
#     file_path = os.path.join(folder_path, guessfile)
#     with open(file_path, 'w') as json_file:
#         json.dump(data, json_file, indent=4)
    
#     if verbose:
#         print(f"JSON file '{file_path}' edited successfully.")

# def save(key, value, folder_path='guess', guessfile='lastguess.json', verbose=False):
#     file_path = os.path.join(folder_path, guessfile)
#     if os.path.exists(file_path):
#         with open(file_path, 'r') as json_file:
#             data = json.load(json_file)
#     else:
#         data = {}
    
#     # Update data with the new key-value pair
#     data[key] = value
    
#     # Save the updated data back to the file
#     with open(file_path, 'w') as json_file:
#         json.dump(data, json_file, indent=4)
    
#     if verbose:
#         print(f"JSON file '{file_path}' edited successfully.")

def save(key, value, folder_path='guess', guessfile='lastguess.json', verbose=False):
    file_path = os.path.join(folder_path, guessfile)
    if os.path.exists(file_path):
        with open(file_path, 'r') as json_file:
            data = json.load(json_file)
            if key in data:
                if verbose:
                    print(f"Key '{key}' already exists in '{file_path}'. Skipping.")
                return
    else:
        data = {}
    
    # Update data with the new key-value pair
    data[key] = value
    
    # Save the updated data back to the file
    with open(file_path, 'w') as json_file:
        json.dump(data, json_file, indent=4)
    
    if verbose:
        print(f"JSON file '{file_path}' edited successfully.")

# def lookup(key, json_file='guess/lastguess.json', verbose=False):
#     if verbose:
#         print('key', key)

#     with open(json_file, 'r') as f:
#         data = json.load(f)
#         if key in data:
#             if verbose:
#                 print(data[key])
#             return data[key]
        
#         else:
#             print("Did you enter a STRING as key?")
#             return None


def lookup(key, json_file='guess/lastguess.json', verbose=False):
    if not os.path.exists(json_file):
        print(f"JSON file '{json_file}' does not exist.")
        return None

    if verbose:
        print('key', key)

    with open(json_file, 'r') as f:
        data = json.load(f)
        if key in data:
            if verbose:
                print(data[key])
            return data[key]
        else:
            print("Did you enter a STRING as key?")
            return None

if __name__ == "__main__":
    folder_path = 'guess'
    guessfile = 'lastguess.json'
    key = 7
    value = [-1, -2]
    # save(key, value, folder_path = folder_path, guessfile = guessfile, verbose=True)    # create_json_file
    lookup(str(key), json_file = folder_path+'/'+guessfile, verbose=True)     #lookup_value
    # main()