""" This script defines a function gaussian_convolution 
    that takes a DataFrame, calculates the Gaussian kernel, 
    and convolves it with the input data. The resulting 
    smoothed data is returned as a new DataFrame with the 
    original 'x' values and the convolved 'y' values. 
    You can adjust the kernel_width to control the smoothing effect.
"""


import pandas as pd
import numpy as np
from scipy.signal import convolve

def gaussian_kernel(width, sigma=1.0):
    size = int(2 * width + 1)
    kernel = np.fromfunction(
        lambda x: (1/(sigma * np.sqrt(2 * np.pi))) * 
        np.exp(-0.5 * ((x - width) / sigma) ** 2),
        (size,),
    )
    return kernel / np.sum(kernel)

def gaussian_convolution(dataframe, width):
    x = dataframe['x'].values
    y = dataframe['y'].values
    kernel = gaussian_kernel(width)
    smoothed_y = convolve(y, kernel, mode='same')
    smoothed_df = pd.DataFrame({'x': x, 'y_convolved': smoothed_y})
    return smoothed_df

# Example usage:
if __name__ == "__main__":
    data = {'x': [0, 1, 2, 3, 4],
            'y': [0.1, 0.5, 0.8, 0.5, 0.1]}
    df = pd.DataFrame(data)
    kernel_width = 1.0
    smoothed_data = gaussian_convolution(df, kernel_width)
    print(smoothed_data)
