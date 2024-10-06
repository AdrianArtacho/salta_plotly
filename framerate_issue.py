import gui.gui_enterstring_t as gui_enterstring

# default_framerate = 'None yet'

def main(framerate, established_framerate, verbose=False):
    if framerate != 0:
        if verbose:
            print("framerate issue:", framerate)
        return framerate, established_framerate
    
    else:   # ask
        print("established_framerate:", established_framerate)  # 'None yet'
        
        string_value = gui_enterstring.main(
            "What is the framerate at which this feature was captured?", 
            "Enter float", "Framerate", 
            default_text='45.0', 
            verbose=False
        )
        
        value = float(string_value)
        established_framerate = value
        if verbose:
            print(f"New established_framerate: {value}")
        
        # Return both the value and the updated established_framerate
        return value, established_framerate

if __name__ == "__main__":
    framerate = 0.0
    established_framerate = 'None yet'
    
    # # Simulate multiple calls to main() where established_framerate persists
    # framerate, established_framerate = main(framerate, established_framerate, verbose=True)
    # print(f"After first call: framerate = {framerate}, established_framerate = {established_framerate}")
    
    # # Simulate another call where the framerate is still 0
    # framerate, established_framerate = main(framerate, established_framerate, verbose=True)
    # print(f"After second call: framerate = {framerate}, established_framerate = {established_framerate}")
