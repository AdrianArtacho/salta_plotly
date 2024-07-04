import json
import PySimpleGUI as sg
import string_guessing

def split_path(path):
    # Split the path by both spaces and underscores
    import re
    return re.split('[ _]', path)

def create_window(parts, default_selections=None):
    # Create checkboxes for each part, preselect defaults if provided
    large_font = ('Helvetica', 16)
    layout = [
        [sg.Checkbox(part, default=(part in default_selections), key=part, font=large_font) for part in parts],
        [sg.Text("Custom String:", font=large_font), sg.InputText(key='_CUSTOM_STRING_')],
        [sg.Button('OK'), sg.Button('Cancel')]
    ]

    # return sg.Window('Select Parts of the Path', layout)
    # window = sg.Window('Select Parts of the Path', layout, finalize=True)
    return sg.Window('Select Parts of the Path (TAB + SPACEBAR)', layout, return_keyboard_events=True)

    # Set the focus on the 'OK' button
    # if default_selections:
    #     window.default_button_element = window['OK']

    # return window

def find_negative_index(lst, element):
    try:
        index_from_start = lst.index(element)  # get index from start
        # Calculate negative index
        negative_index = index_from_start - len(lst)
        return negative_index
    except ValueError:
        return None  # or raise an error, or handle it some other way

# def remove_floats_and_custom_elements(input_list):
#     custom_list = ['ts', 'cuts.json']
    
#     def is_convertible_to_float(value):
#         try:
#             float(value)
#             return True
#         except ValueError:
#             return False

#     return [item for item in input_list if not (isinstance(item, float) or (isinstance(item, str) and is_convertible_to_float(item)) or item in custom_list)]

# def remove_floats_and_custom_elements(input_list):
#     custom_list = ['ts', 'cuts.json', 'AUDIO', 'cuts', 'mpipe',
#                    'audio']
    
#     def is_convertible_to_float(value):
#         try:
#             float(value)
#             return True
#         except ValueError:
#             return False

#     return [
#         item for item in input_list 
#         if not (
#             isinstance(item, float) 
#             or (isinstance(item, str) and (is_convertible_to_float(item) or '/' in item))
#             or item in custom_list
#         )
#     ]

# def remove_floats_custom_and_slash_elements(input_list):
#     custom_list = ['ts', 'cuts.json', 'AUDIO', 'cuts', 'mpipe', 'audio', 'd', 'feat']
    
#     def is_convertible_to_float(value):
#         try:
#             float(value)
#             return True
#         except ValueError:
#             return False
    
#     return [
#         item for item in input_list 
#         if not (
#             isinstance(item, float) 
#             or (isinstance(item, str) and is_convertible_to_float(item) and '.' in item)
#             or (isinstance(item, str) and '/' in item)
#             or item in custom_list
#         )
#     ]

def remove_floats_custom_and_substring_elements(input_list):
    custom_list = ['ts', 'cuts.json', 'AUDIO', 'cuts', 
                   'mpipe', 'audio', 'feat', 'd', 'inert', 
                   'S33', 'inf']
    substrings_list = ['interpol', 'audio', 'cello', 'FLUTE', 
                       'mpipe', 'CC-']
    
    def is_convertible_to_float(value):
        try:
            float(value)
            return True
        except ValueError:
            return False
    
    def starts_with_any_substring(value, substrings):
        return any(value.startswith(sub) for sub in substrings)
    
    return [
        item for item in input_list 
        if not (
            isinstance(item, float) 
            or (isinstance(item, str) and is_convertible_to_float(item) and '.' in item)
            or (isinstance(item, str) and '/' in item)
            or (isinstance(item, str) and starts_with_any_substring(item, substrings_list))
            or item in custom_list
        )
    ]

def main(file_path, string_guess=[-1, -2], verbose=False): 
    # file_path = '/Users/artacho/Work/Dissertation/CODE/salta/plotly/INPUT/exp5b_audio-R/exp5b_AUDIO_FLUTES67_ts_ChromaVector2 124984.80899496462_cuts.json'
    parts = split_path(file_path)
    if verbose:
        print(type(parts))
        print(parts)
    pruned_parts = remove_floats_custom_and_substring_elements(parts)
    if verbose:
        print(pruned_parts)
    parts = pruned_parts
    if verbose:
        print(parts)
    # exit()
    number_of_parts = len(parts)
    print("number_of_parts", number_of_parts)
    print("string_guess", string_guess)

    guess_stored_value = string_guessing.lookup(str(number_of_parts))
    print("guess_stored_value", guess_stored_value)

    if guess_stored_value == None:
        string_guess = string_guess
    else:
        string_guess = guess_stored_value

    print("string_guess", string_guess)
    # exit()
    if verbose:
        print("parts", parts)
        print(string_guess)
        print("number_of_parts", number_of_parts)

    guesslist = []
    for guess in string_guess:
        try:
            guestring = parts[guess]
        except IndexError:
            guestring = parts[-1]
        
        guesslist.append(guestring)
        if verbose:
            print("guess", guess, "guestring", guestring)
    
    guessset = set(guesslist)
    default_selections = guessset

    # Create and display the window
    window = create_window(parts, default_selections)

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, 'Cancel'):
            break
        elif event == 'OK' or (event == '\r' and values['_KEYS_'] == '\r'):
            # Collect and concatenate selected parts
            selected_parts = [part for part in parts if values.get(part)]

            print("selected_parts", selected_parts)
            custom_string = values['_CUSTOM_STRING_'].strip()
            concatenated_result = custom_string if custom_string else ''.join(selected_parts)
            # concatenated_result = ''.join(selected_parts)
            # sg.popup('Selected Parts:', concatenated_result)
            break

    window.close()
    
    # Finding negative indices
    if custom_string:
        print("The custom string is:", concatenated_result)
        negative_indices = string_guess
    else:
        negative_indices = [find_negative_index(parts, item) for item in selected_parts]
        
    print("NEGATIVE INDICES--------------------", negative_indices, "(for parts)", number_of_parts)
    string_guessing.save(number_of_parts, negative_indices)

    if verbose:
        print("Defining string:", concatenated_result)
        print("negative indices", negative_indices)
        print("selected parts", selected_parts)

    return concatenated_result, negative_indices, selected_parts


if __name__ == "__main__":
    source_string = '/Users/artacho/Work/Dissertation/CODE/salta/plotly/INPUT/exp5b_audio-R/exp5b_AUDIO_FLUTES67_ts_ChromaVector2 124984.80899496462_cuts.json'
    string_guess = [-3]
    main(source_string, string_guess, verbose=True)