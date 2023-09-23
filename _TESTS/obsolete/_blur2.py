""" Here's a Python script that takes a DataFrame 
    with x and y values, as well as the width of 
    the Gaussian kernel, and performs Gaussian convolution.
"""

import numpy as np
import pandas as pd
from scipy.signal import convolve

def gaussian_kernel(width, sigma=1):
    """Generate a 1D Gaussian kernel."""
    kernel_size = 2 * width + 1
    kernel = np.arange(-width, width + 1)
    kernel = np.exp(-(kernel ** 2) / (2 * sigma ** 2))
    return kernel / np.sum(kernel)

def gaussian_convolution(df, width):
    """Perform Gaussian convolution on a DataFrame."""
    x = df['x'].values
    y = df['y'].values
    kernel = gaussian_kernel(width)
    

    # Mirror the input data to handle edge effects
    mirrored_y = np.concatenate([y[::-1], y, y[::-1]])
    
    
    # Perform convolution
    convolved_y = convolve(mirrored_y, kernel, mode='valid')
    print("Convolution succesful.")
    

    print(len(x))
    print(len(convolved_y))
    exit()

    # Create a new DataFrame with the convolved data
    result_df = pd.DataFrame({'x': x, 'convolved_y': convolved_y})
    exit()

    return result_df

# Example usage:
if __name__ == "__main__":
    # Create a sample DataFrame with x and y values
    data = {'x': np.linspace(0, 10, 100),
            'y': np.sin(np.linspace(0, 10, 100))}
    df = pd.DataFrame(data)

    # Specify the width of the Gaussian kernel
    width = 5

    # Perform Gaussian convolution
    convolved_df = gaussian_convolution(df, width)

    # Print the resulting DataFrame
    print(convolved_df)
