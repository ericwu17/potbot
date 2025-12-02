import smbus2
import time

# Use the correct I2C bus for your Raspberry Pi
# For Pi 4, typically bus 1
bus = smbus2.SMBus(1)

# Replace this with your WonderEcho I2C address
DEVICE_ADDR = 0x34

# Register where the module stores the latest command
COMMAND_REG = 0x64  # example, adjust based on your module

def read_command():
    try:
        # Read a byte from the command register
        data = bus.read_i2c_block_data(DEVICE_ADDR, COMMAND_REG, 2)
        return data
    except Exception as e:
        print("Error reading from device:", e)
        return None

while True:
    cmd = read_command()
    if cmd is not None:
        if cmd != 0:
            print(f"Received command ID: {cmd}")
        else:
            pass
            # print("No command received")
    else:
        print("Could not read command")
    time.sleep(0.1)

