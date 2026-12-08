import time
# Empty and over load are 9.9e+37, 1.0, 0.0
### NEED TO GET THE TIMING RIGHT
def frequency_measurement(my_instrument, function, current, timeout):
    """

    :param my_instrument:
    :param current:
    :param function:
    :param twoMegBool:
    :param freqDict:

    :return:
    """

    # Clear previous state
    # Clear previous state
    my_instrument.write('*RST')
    my_instrument.write('*CLS')
    time.sleep(2)

    # Sets trigger to external
    my_instrument.write(':TRIG:SOUR EXT')
    time.sleep(2)
    # Sets function to param in function
    my_instrument.write(':FUNC:IMP:TYPE ', function)
    time.sleep(2)
    # Sets current
    my_instrument.write(':CURR ', current)
    time.sleep(2)
    # Displays list sweep
    my_instrument.write(':DISP:PAGE LIST')

    my_instrument.write(':LIST:FREQ ',
                       '20, 21.1851, 22.4404, 23.77, 25.1785, 26.6704, 28.2508, 29.9247, 31.6979, 33.5761, 35.5656, 37.673, 39.9052, 42.2698, 44.7744, 47.4275, 50.2377, 53.2145, 56.3677, 59.7077, 63.2456, 66.9931, 70.9627, 75.1675, 79.6214, 84.3393, 89.3367, 94.6303, 100.237, 106.177, 112.468, 119.132, 126.191, 133.669, 141.589, 149.979, 158.866, 168.279, 178.25, 188.812, 200, 211.851, 224.404, 237.7, 251.785, 266.704, 282.508, 299.247, 316.979, 335.761, 355.656, 376.73, 399.052, 422.698, 447.744, 474.275, 502.377, 532.145, 563.677, 597.077, 632.456, 669.931, 709.627, 751.675, 796.214, 843.393, 893.367, 946.303, 1002.37, 1061.77, 1124.68, 1191.32, 1261.91, 1336.69, 1415.89, 1499.79, 1588.66, 1682.79, 1782.5, 1888.12, 2000, 2118.51, 2244.04, 2377, 2517.85, 2667.04, 2825.08, 2992.47, 3169.79, 3357.61, 3556.56, 3767.3, 3990.52, 4226.98, 4477.44, 4742.75, 5023.77, 5321.45, 5636.77, 5970.77, 6324.56, 6699.31, 7096.27, 7516.75, 7962.14, 8433.93, 8933.67, 9463.03, 10023.7, 10617.7, 11246.8, 11913.2, 12619.1, 13366.9, 14158.9, 14997.9, 15886.6, 16827.9, 17825, 18881.2, 20000, 21185.1, 22440.4, 23770, 25178.5, 26670.4, 28250.8, 29924.7, 31697.9, 33576.1, 35565.6, 37673, 39905.2, 42269.8, 44774.4, 47427.5, 50237.7, 53214.5, 56367.7, 59707.7, 63245.6, 66993.1, 70962.7, 75167.5, 79621.4, 84339.3, 89336.7, 94630.3, 100237, 106177, 112468, 119132, 126191, 133669, 141589, 149979, 158866, 168279, 178250, 188812, 200000, 211851, 224404, 237700, 251785, 266704, 282508, 299247, 316979, 335761, 355656, 376730, 399052, 422698, 447744, 474275, 502377, 532145, 563677, 597077, 632456, 669931, 709627, 751675, 796214, 843393, 893367, 946303, 1002370, 1061770, 1124680, 1191320, 1261910, 1336690, 1415890, 1499790, 1588660, 1682790, 1782500, 1888120, 2000000')
    time.sleep(2)
    # Set memory buffer to 200
    my_instrument.write(':MEM:DIM DBUF, ', '201')

    # Enables data buffer memory to store measurement data
    my_instrument.write(':MEM:FILL DBUF')
    time.sleep(2)
    # Triggers to start the sweep
    my_instrument.write(':TRIG:IMM')
    time.sleep(timeout)


    # Read memory and store it in final_data variable
    final_data = my_instrument.query_ascii_values(':MEM:READ? DBUF')
    my_instrument.write(':MEM:CLE DBUF')
    my_instrument.write(':DISP:PAGE MEAS')
    return final_data



