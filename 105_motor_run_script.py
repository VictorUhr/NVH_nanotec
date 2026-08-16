# motor_run_script.py
import time

from device_functions_example import scan_devices
from nanotec_nanolib.Nanolib import OdIndex
from menu_utils import *
from bus_functions_example import *
from device_functions_example import *

#OdIndex.odTargetVelocity = Nanolib.OdIndex(0x60FF, 0x00)
OdIndex.odVelocityActualValue = Nanolib.OdIndex(0x606C, 0x00)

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


def start_motor_velocity(speed_rpm, disconnect_after_run=False):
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

            # Start the motor velocity
            run_motor_velocity2(ctx, speed_rpm=speed_rpm)

            read_resultVel = ctx.nanolib_accessor.readNumber(ctx.active_device, OdIndex.odVelocityActualValue)
            if read_resultVel.hasError():
                actual_velocity = 0
                handle_error_message(ctx,f"Error reading actual velocity: {read_resultVel.getError()}")
            else:
                actual_velocity = read_resultVel.getResult()
                print(f"Actual velocity: {actual_velocity} rpm")

            if disconnect_after_run:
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
        else:
            print("Failed to initialize context. Exiting.")
        if ctx.active_device is not None:
            # Stop the motor
            ctx.nanolib_accessor.writeNumber(ctx.active_device, 0x06, OdIndex.odControlWord, 16)
            print("Motor stopped.")
            disconnect_device(ctx)
            close_bus_hardware(ctx)
            get_device_name(ctx)
            openable_bus_hw_ids = Menu.get_openable_bus_hw_ids(ctx)
            print(f"Is open Hardware: {ctx.nanolib_accessor.isBusHardwareOpen(openable_bus_hw_ids[2])}")
            return True
        else :
            print("No active device set. Cannot stop motor.")
            return False

    except Exception as e:
        handle_error_message(f"An error occurred while stopping the motor: {e}")

def actual_velocity(ctx):
    """
    Get the actual velocity of the motor.
    """
    try:
        if ctx.active_device is None:
            print("No active device set.")


        if not ctx.nanolib_accessor :
            ctx = Context()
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

        read_resultVel = ctx.nanolib_accessor.readNumber(ctx.active_device, OdIndex.odVelocityActualValue)
        if read_resultVel.hasError():
            actual_velocity = 0
            handle_error_message(ctx, f"Error reading actual velocity: {read_resultVel.getError()}")
        else:
            actual_velocity = read_resultVel.getResult()
            print(f"Actual velocity: {actual_velocity} rpm")
        if not ctx.nanolib_accessor:
            disconnect_device(ctx)
            close_bus_hardware(ctx)
        return actual_velocity

    except Exception as e:
        handle_error_message(f"An error occurred while getting the actual velocity: {e}")

def main_2():
    start_motor_velocity(50, disconnect_after_run=False)
    time.sleep(10)
    stop_motor_velocity()

def main_3():
    ctx1 = start_motor_velocity(50, disconnect_after_run=False)
    time.sleep(5)
    #print(f"Actual velocity: {ctx1.nanolib_accessor.readNumber(ctx1.active_device, OdIndex.odVelocityActualValue).getResult()} rpm")
    actual_velocity(ctx1)
    time.sleep(5)
    stop_motor_velocity(ctx=ctx1)
if __name__ == "__main__":
    #main_2()
    #main_3()
    stop_motor_velocity(ctx=None)