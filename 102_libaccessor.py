import time
#from nanotec_nanolib import Nanolib, OdIndex
from nanotec_nanolib import *
from menu_utils import *
from device_functions_example import *
from bus_functions_example import *


ctx = Context()
scan_bus_hardware(ctx)
print("Bus hardware found:", ctx.openable_bus_hardware_ids)

t = Menu.get_openable_bus_hw_ids(ctx)


scan_devices(ctx) # Scan for devices on the bus
print("Devices found:", ctx.devices)
print("here")

Nanolib.BusHardwareOptions()
Nanolib.NanoLibAccessor.openBusHardwareWithProtocol()
Nanolib.NanoLibAccessor.scanDevices()
Nanolib.NanoLibAccessor.addDevice()
Nanolib.NanoLibAccessor.connectDevice()

###
# Example: run at 100 rpm for 5 seconds
#run_motor_velocity(ctx, speed_rpm=100, duration_sec=5)
###

#Nanolib.NanoLibAccessor.disconnectDevice()
#Nanolib.NanoLibAccessor.removeDevice()
#Nanolib.NanoLibAccessor.closeBusHardware()