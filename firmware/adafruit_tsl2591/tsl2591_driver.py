# adafruit_tsl2591/tsl2591_driver.py
from adafruit_bus_device.i2c_device import I2CDevice
import time

TSL2591_ADDRESS = 0x29

# Register addresses
COMMAND_BIT = 0xA0
ENABLE_REG = 0x00
CONTROL_REG = 0x01
C0DATAL = 0x14  # Channel 0 low byte
C0DATAH = 0x15  # Channel 0 high byte
C1DATAL = 0x16  # Channel 1 low byte
C1DATAH = 0x17  # Channel 1 high byte

# Enable sensor
ENABLE_POWERON = 0x01
ENABLE_AEN = 0x02  # ALS enable

class TSL2591:
    def __init__(self, i2c):
        self.i2c_device = I2CDevice(i2c, TSL2591_ADDRESS)
        self.enable()

    def enable(self):
        # Power on + ALS enable
        self.i2c_device.write([COMMAND_BIT | ENABLE_REG, ENABLE_POWERON | ENABLE_AEN])
        time.sleep(0.1)

    def _read16(self, low_reg, high_reg):
        buf = [0, 0]
        self.i2c_device.readinto(buf)
        # Read low and high bytes separately
        low = self._read_register(low_reg)
        high = self._read_register(high_reg)
        return (high << 8) | low

    def _read_register(self, reg):
        buf = [0]
        # Write register address
        self.i2c_device.write([COMMAND_BIT | reg])
        # Read single byte
        self.i2c_device.readinto(buf)
        return buf[0]

    @property
    def full_spectrum(self):
        return self._read16(C0DATAL, C0DATAH)

    @property
    def infrared(self):
        return self._read16(C1DATAL, C1DATAH)

    @property
    def visible(self):
        return self.full_spectrum - self.infrared

    @property
    def lux(self):
        # Simple approximation
        return self.visible * 0.1