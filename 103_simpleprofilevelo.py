import nanotec_nanolib.Nanolib as nanolib

# 1. Create and configure BusHardwareId and DeviceId
bus_hw_id = nanolib.BusHardwareId(
    nanolib.BUS_HARDWARE_ID_PROTOCOL_MODBUS_VCP,  # Protocol
    nanolib.BUS_HARDWARE_ID_NANOTEC_VCP,          # Hardware (from your selection)
    "COM6"                                        # Port
)
device_id = nanolib.DeviceId(bus_hw_id, 1)  # Node ID 1

try:
    # 2. Open device (pseudo-code, adjust to your API)
    #device_handle = nanolib.open_device(device_id)
    device_handle = nanolib.DeviceHandle(device_id)

    # 3. Set operation mode to Profile Velocity (mode 3)
    # OD index for operation mode is usually 0x6060, subindex 0
    od_index_mode = nanolib.OdIndex(0x6060, 0)
    device_handle.writeNumber(od_index_mode, 3)

    # 4. Set target velocity (e.g., 1000)
    od_index_velocity = nanolib.OdIndex(0x60FF, 0)
    device_handle.writeNumber(od_index_velocity, 1000)

    # 5. Enable device (set control word, e.g., 0x0F for "enable operation")
    od_index_control = nanolib.OdIndex(0x6040, 0)
    device_handle.writeNumber(od_index_control, 0x0F)

    # 6. The motor should now run at the set velocity

except Exception as e:
    print(f"Error during device operation: {e}")