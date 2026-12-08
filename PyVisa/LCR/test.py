import pyvisa
import time
rm = pyvisa.ResourceManager()

LCR_ADDRESS = "USB0::0x2A8D::0x2F01::MY46618973::0::INSTR"
my_instrument = rm.open_resource(LCR_ADDRESS)

my_instrument.write('*RST; *CLS')
time.sleep(2)
my_instrument.write(':TRIG:SOUR EXT')
time.sleep(2)
my_instrument.write(':FUNC:IMP:TYPE ', 'LSQ')
time.sleep(2)
my_instrument.write(':FREQ ', '20000')
time.sleep(2)
my_instrument.write(':DISP:PAGE LIST')
time.sleep(2)
current_values = [i / 2000 for i in range(1, 201)]
current_values_str = ",".join(str(x) for x in current_values)
my_instrument.write(':LIST:CURR ', current_values_str)
my_instrument.write(':MEM:DIM DBUF, ', str(len(current_values)))
time.sleep(2)
my_instrument.write(':MEM:FILL DBUF')
my_instrument.write(':TRIG:IMM')
time.sleep(35)
my_instrument.write(':DISP:PAGE MEAS')
# Read memory and store it in final_data variable
final_data = my_instrument.query_ascii_values(':MEM:READ? DBUF')
time.sleep(2)
my_instrument.write(':MEM:CLE DBUF')


print(final_data)



