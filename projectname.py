import PySimpleGUI as sg

def main():
    # sg.theme('DarkAmber')   # Add a touch of color
    # All the stuff inside your window.
    layout = [  [sg.Text('All files generated down the line will share this descriptive string at the beginning or their names.')],
                [sg.Text('Enter the name of the feature set'), sg.InputText()],
                [sg.Button('Ok'), sg.Button('Cancel')] ]

    # Create the Window
    window = sg.Window('Feature Set Name', layout)
    # Event Loop to process "events" and get the "values" of the inputs
    while True:
        event, values = window.read()
        if event == sg.WIN_CLOSED or event == 'Cancel': # if user closes window or clicks cancel
            break
        print('Feature Set name is:', values[0])
    
        if event == 'Ok':
            window.close()
            return values[0]
        

    window.close()
    # return values[0]

if __name__ == "__main__":
    main()