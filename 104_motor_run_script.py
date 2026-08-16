# motor_run_script.py
import time

from device_functions_example import scan_devices
from nanotec_nanolib.Nanolib import OdIndex
from menu_utils import *
from bus_functions_example import *
from device_functions_example import *


def run_motor_velocity(ctx, speed_rpm, duration_sec):
    if ctx.active_device is None:
        print("No active device set.")
        return

    # Stop any running NanoJ program
    ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x00, OdIndex.odNanoJControl, 32)
    # Set Profile Velocity mode
    ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x03, OdIndex.odModeOfOperation, 8)
    # Set speed
    ctx.nanolib_accessor.writeNumber(ctx.active_device, speed_rpm, OdIndex.odTargetVelocity, 32)
    # Enable operation
    for cmd in [0x06, 0x07, 0x0F]:
        ctx.nanolib_accessor.writeNumber(ctx.active_device, cmd, OdIndex.odControlWord, 16)

    print(f"Motor running at {speed_rpm} rpm for {duration_sec} seconds...")
    time.sleep(duration_sec)

    # Stop the motor
    ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x06, OdIndex.odControlWord, 16)
    print("Motor stopped.")


def run_motor_velocity2(ctx, speed_rpm):
    try:
        if ctx.active_device is None:
            print("No active device set.")
            return

        # Stop any running NanoJ program
        ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x00, OdIndex.odNanoJControl, 32)
        # Set Profile Velocity mode
        ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x03, OdIndex.odModeOfOperation, 8)
        # Set speed
        ctx.nanolib_accessor.writeNumber(ctx.active_device, speed_rpm, OdIndex.odTargetVelocity, 32)
        # Enable operation
        for cmd in [0x06, 0x07, 0x0F]:
            ctx.nanolib_accessor.writeNumber(ctx.active_device, cmd, OdIndex.odControlWord, 16)

        print(f"Motor running at {speed_rpm} rpm")
    except Exception as ex:
        handle_error_message(f"An error occurred while running the motor velocity: {ex}")

def sub_motor_velocity(speed_rpm, duration_sec):
    try:
        ctx = Context()

        if ctx.nanolib_accessor is not None:
            bus_hw_options = scan_bus_hardware(ctx)
            ctx.nanolib_accessor.listAvailableBusHardware()
            # Print the list of openable bus hardware IDs
            scan_bus_hardware(ctx)
            openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
            for bus_hw_id in openable_bus_hw_ids:
                print(f"Protocol: {bus_hw_id.getProtocol()}, Name: {bus_hw_id.getName()}, ID: {bus_hw_id.toString()}")

            ctx.selected_option = 3  # Simulate user selecting the third bus hardware option
            open_bus_hardware(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")

            # Scan for devices on the bus
            scan_devices(ctx)
            connectable_devices = Menu.get_connectable_device_ids(ctx)
            for device_id in connectable_devices:
                print(f"Device ID: {device_id.getDeviceId()}, bus hardware: {device_id.getBusHardwareId()}, description: {device_id.getDescription()}")
            ctx.selected_option = 1
            connect_device(ctx)
            get_device_name(ctx)
            get_device_vendor_id(ctx)

            # Example: run at 100 rpm for 5 seconds
            run_motor_velocity(ctx, speed_rpm=speed_rpm, duration_sec=duration_sec)
            disconnect_device(ctx)
            close_bus_hardware(ctx)
            get_device_name(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")
        else:
            print("Failed to initialize context. Exiting.")
    except Exception as e:
        handle_error_message(f"An error occurred while running the motor script: {e}")

def start_motor_velocity(speed_rpm):
    """
    Start the motor velocity with default parameters.
    """
    try:
        ctx = Context()

        if ctx.nanolib_accessor is not None:
            bus_hw_options = scan_bus_hardware(ctx)
            ctx.nanolib_accessor.listAvailableBusHardware()
            # Print the list of openable bus hardware IDs
            scan_bus_hardware(ctx)
            openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
            for bus_hw_id in openable_bus_hw_ids:
                print(f"Protocol: {bus_hw_id.getProtocol()}, Name: {bus_hw_id.getName()}, ID: {bus_hw_id.toString()}")

            ctx.selected_option = 3  # Simulate user selecting the third bus hardware option
            open_bus_hardware(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")

            # Scan for devices on the bus
            scan_devices(ctx)
            connectable_devices = Menu.get_connectable_device_ids(ctx)
            for device_id in connectable_devices:
                print(f"Device ID: {device_id.getDeviceId()}, bus hardware: {device_id.getBusHardwareId()}, description: {device_id.getDescription()}")
            ctx.selected_option = 1
            connect_device(ctx)
            get_device_name(ctx)
            get_device_vendor_id(ctx)

            # Example: run at 100 rpm for 5 seconds
            run_motor_velocity2(ctx, speed_rpm=speed_rpm)

            disconnect_device(ctx)
            close_bus_hardware(ctx)

            return ctx
        else:
            print("Failed to initialize context. Exiting.")
    except Exception as e:
        handle_error_message(f"An error occurred while running the motor script: {e}")

def stop_motor_velocity(ctx=None):
    """
    Stop the motor velocity.
    """
    try:
        if ctx is None:
            ctx = Context()
            try:
                scan_bus_hardware(ctx)
                openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
                ctx.selected_option = 3  # Simulate user selecting the third bus hardware option
                open_bus_hardware(ctx)
                print(f"Name: {openable_bus_hw_ids[2].getName()}, ID: {openable_bus_hw_ids[2].toString()}")
                print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")

                scan_devices(ctx)
                ctx.selected_option = 1  # Simulate user selecting the first device
                print(f"Device ID: {ctx.connectable_device_ids[0].getDeviceId()}, bus hardware: {ctx.connectable_device_ids[0].getBusHardwareId()}, description: {ctx.connectable_device_ids[0].getDescription()}")
                connect_device(ctx)
            except Exception as ex:
                print("No active device set.")
                return

            # Stop the motor
            ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x06, OdIndex.odControlWord, 16)
            print("Motor stopped.")
            disconnect_device(ctx)
            close_bus_hardware(ctx)
            get_device_name(ctx)
            openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")
            return True
        else:
            print("Failed to initialize context. Exiting.")
    except Exception as e:
        handle_error_message(f"An error occurred while stopping the motor: {e}")

def main_1():
    """
    Main function to run the motor velocity example.
    """
    try:
        ctx = Context()

        if ctx.nanolib_accessor is not None:
            bus_hw_options = scan_bus_hardware(ctx)
            ctx.nanolib_accessor.listAvailableBusHardware()
            # Print the list of openable bus hardware IDs
            scan_bus_hardware(ctx)
            openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
            for bus_hw_id in openable_bus_hw_ids:
                print(f"Protocol: {bus_hw_id.getProtocol()}, Name: {bus_hw_id.getName()}, ID: {bus_hw_id.toString()}")

            ctx.selected_option = 3  # Simulate user selecting the third bus hardware option
            open_bus_hardware(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")

            # Scan for devices on the bus
            scan_devices(ctx)
            connectable_devices = Menu.get_connectable_device_ids(ctx)
            for device_id in connectable_devices:
                print(f"Device ID: {device_id.getDeviceId()}, bus hardware: {device_id.getBusHardwareId()}, description: {device_id.getDescription()}")
            ctx.selected_option = 1
            connect_device(ctx)
            get_device_name(ctx)
            get_device_vendor_id(ctx)

            # Example: run at 100 rpm for 5 seconds
            run_motor_velocity(ctx, speed_rpm=100, duration_sec=10)
        else:
            print("Failed to initialize context. Exiting.")
    except Exception as e:
        handle_error_message(f"An error occurred while running the motor script: {e}")

def main_2():
    start_motor_velocity(50)
    time.sleep(10)
    stop_motor_velocity()

if __name__ == "__main__":
    #main_1()
    main_2()