""" Plots the two columns from a dataframe

*Args:
    filepath (str): The file location of the CSV file
    save_plot (bool): Whether or not to save the plot in the same folder as the CSV
        (default is False)
    return_values (bool): Whether or not to return the values as a dataframe
        (default is False)
    x_column (str): Name of the column with the X values
        (default is 'x_axis')
    y_column (str): Name of the column with the Y values
        (default is 'y_axis')
    savepath (str): Custom file location to save the plot

Returns:
    It displays the plot.
    If save_plot ==  TRUE, it also saves the plot as a PNG file.
"""

import pandas as pd
import matplotlib.pyplot as plt



def main(*argv):
    ## Default values----------------
    filepath = 'OUTPUT/test-7f.csv'
    save_plot = False       
        #False: plot not saved as image; 
        #True: plot saved under the same name (.png)
    return_values = True
    x_column = 'x_axis'
    y_column = 'y_axis'
    ##-------------------------------

    num_of_args = len(argv)
    # print(num_of_args)

    if num_of_args >= 1:  # path to file (str)
        filepath = argv[0]
        name_only = filepath.split('.')[0]
        savepath = name_only + '.png'
    
    if num_of_args >= 2: # (bool)
        save_plot = argv[1]

    if num_of_args >= 3: # (bool)
        return_values = argv[2]


    if num_of_args >= 4:
        x_column = argv[3]

    if num_of_args >= 5:
        y_column = argv[4]

    if num_of_args >=6:
        savepath = argv[5]


    print("plotting", filepath)
    df = pd.read_csv(filepath)
    # df = df.drop(columns=['feature', 'tuple'])
    df = df[[x_column, y_column]]
    print(type(df))
    print(df.shape)

    df.plot(x=x_column, y=y_column)


    if save_plot == True:
        plt.savefig(savepath)
        print("Plot saved as", savepath)
    else:
        plt.show()
    
    if return_values:
        return df

if __name__ == "__main__":
    main()