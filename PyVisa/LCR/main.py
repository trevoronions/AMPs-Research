import frequency_sweep as fs
import pyvisa
import post_processing as pp
import pandas as pd
import current_sweep as cs
from pathlib import Path
rm = pyvisa.ResourceManager()
all_functions = ['LSQ', 'LSD', 'LSRS', 'LSRD', 'LPRP', 'LPG',
                 'ZTD', 'RX']

# Change these variables
core_name = "GRC4x067_SA400MPa-475C_N2_NF450C_10min_2MHz_60mA"
LCR_ADDRESS = "USB0::0x2A8D::0x2F01::MY46618973::0::INSTR"
save_path = rf"D:\GRC4.067 test results"
lim_functions = ['LSQ', 'RX', 'ZTD'] # can change for loop in function to do all functions of the LCR
sheet_name = "Frequency Sweep"
current = '0.06' # Max current is 100mA or 0.1
frequency = '2000000' # Max frequency is 2MHz
measure_frequency = True

# Dictionary of all the data
data = {}
lcr = rm.open_resource(LCR_ADDRESS)

### COULD MAKE THIS SET THE CONTROL VARIABLES THEN RETAIN THE SWEEP FOR THE REST OF THE PARAMS
for function in lim_functions: #can change to all_functions if needing to do all
    # Take measurement
    if measure_frequency:
        if function == 'LSRD':
            output = (fs.frequency_measurement(lcr, function, current, 95))
        else:
            output = (fs.frequency_measurement(lcr, function, current, 45))
    else:
        if function == 'LSRD':
            output = (cs.current_measurement(lcr, function, frequency, 95))
        else:
            output = (cs.current_measurement(lcr, function, frequency, 25))
    primary, secondary, overload_index = pp.extract_output_measurements(output)

    # Store only the columns we want
    if function == 'LSQ':
        data['Ls'] = primary
        data['Q'] = secondary

    elif function == 'LSD':
        # Ls already collected above
        data['D'] = secondary

    elif function == 'LSRS':
        # Ls already collected above
        data['Rs'] = secondary

    elif function == 'LSRD':
        # Ls already collected above
        data['Rd'] = secondary

    elif function == 'LPRP':
        data['Lp'] = primary
        data['Rp'] = secondary

    elif function == 'LPG':
        # Lp already collected above
        data['G'] = secondary

    elif function == 'ZTD':
        data['Z'] = primary
        data['Theta'] = secondary

    elif function == 'RX':
        data['R'] = primary
        data['X'] = secondary
    print(f"\nFunction: {function}")
    print(f"Raw output length: {len(output)}")
    print(f"Primary length: {len(primary)}")
    print(f"Secondary length: {len(secondary)}")
    print(f"Overloads: {overload_index}")


# Convert everything to one table
df = pd.DataFrame(data)
print(df)
df.to_excel((Path(save_path) / Path(core_name).with_suffix(".xlsx")), sheet_name = sheet_name, index=False)
print("Excel file created.")