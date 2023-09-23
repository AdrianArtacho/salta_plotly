import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF

def gaussian_convolution(input_array, width):
    """
    Create a Gaussian convolution of an input array using scikit-learn.

    Parameters:
    - input_array: NumPy array, the input data to be convolved.
    - width: float, the width of the Gaussian kernel.

    Returns:
    - convolved_array: NumPy array, the result of the convolution.
    """

    # Create an array of x-values corresponding to the input_array
    x = np.arange(len(input_array)).reshape(-1, 1)

    # Define the Gaussian kernel with the specified width
    kernel = width * RBF(length_scale=1.0)

    # Create a GaussianProcessRegressor with the defined kernel
    gp = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10)

    # Fit the Gaussian process to the x-values and input_array
    gp.fit(x, input_array)

    # Predict the values of the Gaussian process at the same x-values
    _, std_dev = gp.predict(x, return_std=True)

    # Return the standard deviation as the result of the convolution
    return std_dev

# Example usage:
if __name__ == "__main__":
    # Create an example input array (you can replace this with your own data)
    input_array = np.array([1, 2, 3, 4, 5, 4, 3, 2, 1])

    # Set the width of the Gaussian kernel
    width = 1.0

    # Calculate the Gaussian convolution
    convolved_array = gaussian_convolution(input_array, width)

    print("Input Array:", input_array)
    print("Gaussian Convolution:", convolved_array)
