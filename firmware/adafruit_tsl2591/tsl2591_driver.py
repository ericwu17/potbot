# adafruit_tsl2591/tsl2591_driver.py
from adafruit_bus_device.i2c_device import I2CDevice

TSL2591_ADDRESS = 0x29

class TSL2591:
    def __init__(self, i2c):
        self.i2c_device = I2CDevice(i2c, TSL2591_ADDRESS)
        # Add sensor init commands here if needed

    @property
    def lux(self):
        return 123  # placeholder, replace with real reading

    @property
    def visible(self):
        return 120

    @property
    def infrared(self):
        return 3

    @property
    def full_spectrum(self):
        return 123