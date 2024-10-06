import json
import string_guessing

local_discarded_list = []
preapproved_parts = ['left', 'right',
                     'ankle', 'ear', 'elbow', 'eye', 'inner', 'outer', 'index', 'heel', 'foot', # MPIPE
                     'hip', 'knee', 'pinky', 'shoulder', 'thumb', 'wrist', 'mouth', 'nose',     # MPIPE
                    ]

def split_path(path):
    """Split the path by both spaces and underscores."""
    import re
    return re.split('[ _]', path)

def find_negative_index(lst, element):
    """Find the negative index of an element in the list."""
    try:
        index_from_start = lst.index(element)  # get index from start
        # Calculate negative index
        negative_index = index_from_start - len(lst)
        return negative_index
    except ValueError:
        return None  # or raise an error, or handle it some other way

def remove_floats_custom_and_substring_elements(input_list):
    """Remove floats and elements based on custom and substring rules."""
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
            or (is_convertible_to_float(item) and '.' in item)
            or ('/' in item)
            or starts_with_any_substring(item, substrings_list)
            or item in custom_list
        )
    ]

def terminal_select_parts(parts, default_selections=None, verbose=False):
    """Allow the user to select parts via terminal input."""
    # print("Please select the parts to include (y = yes, n = no):")
    
    selected_parts = []
    for part in parts:
        if part not in local_discarded_list: ##AAB
            default_choice = 'y' if part in default_selections else 'n'
            if part in preapproved_parts:
                choice = 'y'
                # print("Preapproved, hence 'y'")
            else:
                choice = input(f"Include '{part}'? (y/n) [default={default_choice}]: ").strip().lower()
            
            # print("choice:", choice)
            if not choice:
                choice = default_choice
                # print("not choice!")
            if choice == 'y':
                selected_parts.append(part)
                # print("yes choice!")
            if choice == 'n':
                local_discarded_list.append(part)
                print("local_discarded_list:", local_discarded_list)
    
    return selected_parts

def main(file_path, string_guess=[-1, -2], verbose=False): 
    parts = split_path(file_path)
    if verbose:
        print(type(parts))
        print(parts)
    
    pruned_parts = remove_floats_custom_and_substring_elements(parts)
    # if verbose:
    print("Pruned parts:", pruned_parts)
    
    parts = pruned_parts
    number_of_parts = len(parts)
    if verbose:
        print(f"Number of parts: {number_of_parts}")
        print(f"Initial string guess: {string_guess}")

    guess_stored_value = string_guessing.lookup(str(number_of_parts))
    if guess_stored_value is not None:
        string_guess = guess_stored_value

    if verbose:
        print(f"Adjusted string guess: {string_guess}")
        print(f"Parts to choose from: {parts}")

    # Default selections based on guessed parts
    guesslist = [parts[guess] if guess < len(parts) else parts[-1] for guess in string_guess]
    guessset = set(guesslist)

    # Terminal-based part selection
    selected_parts = terminal_select_parts(parts, default_selections=guessset)

    # Create a default concatenated string from the selected parts
    suggested_string = ''.join(selected_parts)

    # Ask for a custom string, pre-suggested with the concatenated result from the selected parts
    custom_string = input(f"------> '{suggested_string}' (ENTER to validate or type custom string): ").strip()

    # If the user didn't enter a custom string, use the suggested string
    if not custom_string:
        custom_string = suggested_string

    if verbose:
        print(f"Concatenated result: {custom_string}")

    # Calculate negative indices
    if custom_string:
        negative_indices = string_guess
    else:
        negative_indices = [find_negative_index(parts, item) for item in selected_parts]

    if verbose:
        print(f"Negative indices: {negative_indices} (for {len(parts)} parts)")

    # Save the guess to the string_guessing module
    string_guessing.save(number_of_parts, negative_indices)

    if verbose:
        print(f"Final string: {custom_string}")
        print(f"Selected parts: {selected_parts}")
    
    return custom_string, negative_indices, selected_parts


if __name__ == "__main__":
    # source_string = '/Users/artacho/Work/Dissertation/CODE/salta/plotly/INPUT/exp5b_audio-R/exp5b_AUDIO_FLUTES67_ts_ChromaVector2 124984.80899496462_cuts.json'
    source_string = 'INPUT/exp17a_cuts_audio_jsonExchange/LigetiSonate.wav_stS65_ts_Chroma_Vector_1 33311.64321999202_cuts.json'
    string_guess = [-3]
    main(source_string, string_guess, verbose=False)
