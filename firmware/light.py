# light.py
import time
import board      # your local board/__init__.py
import busio      # your local busio/__init__.py
import adafruit_tsl2591
from adafruit_bus_device.i2c_device import I2CDevice

# Initialize I2C bus
i2c = busio.I2C(board.SCL, board.SDA)

# Initialize TSL2591 sensor
sensor = adafruit_tsl2591.TSL2591(i2c)

# Main loop to read values
while True:
    print("Lux:", sensor.lux)
    print("Visible:", sensor.visible)
    print("Infrared:", sensor.infrared)
    print("Full Spectrum:", sensor.full_spectrum)
    print("-" * 30)
    time.sleep(1)


