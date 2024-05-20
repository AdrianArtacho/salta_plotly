import PySimpleGUI as sg

def main(preselected=1, options=("Extract Feature name from 'source' key in  the exchange JSON file.",
                                 "Extract Feature name from file name."),
                                 verbose=False):
    # Define your preselected option and other option
    
    if verbose:
        print(preselected)
    
    if preselected == 1:
        other = 2
    elif preselected == 2:
        other = 1
    
    if verbose:
        print(other)
    # exit()

    preselected_option = options[preselected-1]
    other_option = options[other-1]

    # Create the popup window
    large_font = ('Helvetica', 16)
    layout = [
        [sg.Text("Choose an option:", font=large_font)],
        [sg.Button(preselected_option, font=large_font), sg.Button(other_option, font=large_font)]
    ]
    window = sg.Window("Choose Option", layout)

    # Display the window and read the user's choice
    event, _ = window.read()

    # Determine the user's choice based on the event
    if event == preselected_option:
        user_choice = preselected_option
    else:
        user_choice = other_option

    # Close the window
    window.close()

    # Now you have the user's choice stored in user_choice variable
    if verbose:
        print("User's choice:", user_choice)
    
    numeric_choice = options.index(user_choice)
    numeric_from_1 = numeric_choice + 1
    
    if verbose:
        print(numeric_from_1)
    
    return numeric_from_1, user_choice

if __name__ == "__main__":
    main(verbose=True)