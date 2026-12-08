import time



def current_measurement(my_instrument, function, frequency, timeout):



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

    # Set frequency
    my_instrument.write(':FREQ ', frequency)
    time.sleep(2)

    # Displays List sweep
    my_instrument.write(':DISP:PAGE LIST')

    # Creating the linear current list
    current_values = [i / 2000 for i in range(1, 201)]
    current_values_str = ",".join(str(x) for x in current_values)
    my_instrument.write(':LIST:CURR ', current_values_str)
    time.sleep(2)

    # Set memory buffer to 200
    my_instrument.write(':MEM:DIM DBUF, ', str(len(current_values)))
    time.sleep(2)
    # Enables data buffer memory to store measurement data
    my_instrument.write(':MEM:FILL DBUF')
    time.sleep(2)
    # Triggers to start the sweep
    my_instrument.write(':TRIG:IMM')
    time.sleep(timeout)
    my_instrument.write(':DISP:PAGE MEAS')
    time.sleep(2)
    # Read memory and store it in final_data variable
    final_data = my_instrument.query_ascii_values(':MEM:READ? DBUF')
    time.sleep(2)
    my_instrument.write(':MEM:CLE DBUF')
    my_instrument.write(':DISP:PAGE MEAS')

    return final_data





