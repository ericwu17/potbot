# adafruit_tsl2591/tsl2591_driver.py
from adafruit_bus_device.i2c_device import I2CDevice
import time

TSL2591_ADDRESS = 0x29

COMMAND_BIT = 0xA0
ENABLE_REG = 0x00
CONTROL_REG = 0x01
C0DATAL = 0x14
C0DATAH = 0x15
C1DATAL = 0x16
C1DATAH = 0x17

ENABLE_POWERON = 0x01
ENABLE_AEN = 0x02

class TSL2591:
    def __init__(self, i2c):
        self.i2c_device = I2CDevice(i2c, TSL2591_ADDRESS)
        self.enable()

    def enable(self):
        self.i2c_device.write([COMMAND_BIT | ENABLE_REG, ENABLE_POWERON | ENABLE_AEN])
        time.sleep(0.1)

    def _read16(self, low_reg, high_reg):
        # Read low and high bytes correctly
        low = self._read_register(low_reg)
        high = self._read_register(high_reg)
        return (high << 8) | low

    def _read_register(self, reg):
        buf = [reg]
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
        # Approximation
        return self.visible * 0.1