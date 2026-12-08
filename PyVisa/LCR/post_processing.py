import time
import pandas as pd

def extract_output_measurements(measurements):
    """
    Function to extract primary and secondary output measurements from a list of measurements

    :param measurements: list of measurements

    :return primary_output: list of primary output measurements
    :return secondary_output: list of secondary output measurements
    :return overload_index: indices of measurements where an overload occurred
    """


    # Remove overload points to allow for data to be saved
    # Keep track of index of the frequency the overload is happening at
    overload = []
    for i in range(len(measurements)):
        if measurements[i] >= 1e30:
            overload.append(i)
    overload_index = [int(overload[i]/4) for i in range(len(overload))
                      if i % 2==0]

    # Remove empty and overload entries
    # [0.0 status and bin no. of every measurement]
    measurements = [item for item in measurements if item not in [9.9e+37, 9.9e+37, 3, 0.0]]

    # Extract primary output and secondary output
    primary_output = [measurements[i] for i in range(len(measurements)) if i % 2==0]
    secondary_output = [measurements[i] for i in range(len(measurements)) if i % 2!=0]

    return primary_output, secondary_output, overload_index

# def gen_filename(sample, independentVar, maxIndependentVar, numbTurns,  ):

def write(independent_column, measurements, filename, save_location,
          all_functions):

    for function in all_functions:
        output1, output2, index = extract_output_measurements(measurements)
