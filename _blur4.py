""" This script provides a Gaussian convolution function that smoothes 
    the 'y' values of the input dataframe using a Gaussian kernel of a 
    specified width. The smoothed data is then returned as a new dataframe.
"""

import numpy as np
import pandas as pd

def gaussian_kernel(kernel_width, num_points=1000):
    """
    Generate a Gaussian kernel.
    
    Parameters:
    - kernel_width: the width of the Gaussian kernel.
    - num_points: number of points for the kernel. The default is 1000.
    
    Returns:
    - kernel: a Gaussian kernel.
    """
    # Define the x values for the kernel: from -3*sigma to 3*sigma.
    x = np.linspace(-3*kernel_width, 3*kernel_width, num_points)
    
    # Calculate the Gaussian function for each x.
    kernel = (1 / (kernel_width * np.sqrt(2 * np.pi))) * np.exp(-x**2 / (2 * kernel_width**2))
    
    # Normalize the kernel so that it sums to 1.
    kernel /= kernel.sum()
    
    return kernel

def gaussian_convolution(df, kernel_width):
    """
    Perform a Gaussian convolution on a dataframe with x and y coordinates.
    
    Parameters:
    - df: a dataframe with 'x' and 'y' columns.
    - kernel_width: the width of the Gaussian kernel.
    
    Returns:
    - result_df: a new dataframe with the smoothed 'x' and 'y' values.
    """
    # Generate the Gaussian kernel.
    kernel = gaussian_kernel(kernel_width)
    
    # Convolve the y values with the Gaussian kernel.
    y_smoothed = np.convolve(df['y_axis'], kernel, mode='same')
    
    # Create a new dataframe for the smoothed data.
    result_df = pd.DataFrame({
        'x': df['x_axis'],
        'y': y_smoothed
    })
    
    return result_df

# Example Usage:
# Assuming you have a dataframe `data` with 'x' and 'y' columns:
# data = pd.DataFrame({'x': [list of x values], 'y': [list of y values]})
# smoothed_data = gaussian_convolution(data, kernel_width=0.5)
