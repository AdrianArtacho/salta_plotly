import PySimpleGUI as sg
import gui.gui_button_t as gui_button

def main(preselected=1, options=("Extract Feature name from 'source' key in  the exchange JSON file.",
                                 "Extract Feature name from file name."),
                                 verbose=False,
                                 pysimple=False):
    # Define your preselected option and other option
    
    # if verbose:
    #     print(preselected)
    
    if preselected == 1:
        other = 2
    elif preselected == 2:
        other = 1
    
    # if verbose:pysimple
    # exit()

    preselected_option = options[preselected-1]
    other_option = options[other-1]

    if pysimple:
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

        numeric_choice = options.index(user_choice)
        numeric_from_1 = numeric_choice + 1

        print("RETURNING: numeric_from_1 =", numeric_from_1, "| user_choice =", user_choice)
    
    else:
        user_choice = gui_button.main(options, default_option=1, 
            dialog_text="Choose Option",
            title="Choice", verbose=False,
            #  size=(20, 1)
            )

        print(user_choice)
        numeric_choice = options.index(user_choice)
        numeric_from_1 = numeric_choice + 1
        # Now you have the user's choice stored in user_choice variable
        # if verbose:
        #     print("User's choice:", user_choice)
        

        
        # if verbose:
        #     print(numeric_from_1)
        
        # print("RETURNING: numeric_from_1 =", numeric_from_1, "| user_choice =", user_choice)
        print("RETURNING: numeric_from_1 =", numeric_from_1, "| user_choice =", user_choice)
    
    return numeric_from_1, user_choice

if __name__ == "__main__":
    main(verbose=True)