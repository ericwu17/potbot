from adafruit_bus_device.i2c_device import I2CDevice
import time

TSL2591_ADDRESS = 0x29

COMMAND_BIT = 0xA0
ENABLE_REG = 0x00
CONTROL_REG = 0x01

C0DATAL = 0x14  # Channel 0 low byte
C0DATAH = 0x15  # Channel 0 high byte
C1DATAL = 0x16  # Channel 1 low byte
C1DATAH = 0x17  # Channel 1 high byte

ENABLE_POWERON = 0x01
ENABLE_AEN = 0x02

# Integration time options
INTEGRATION_100MS = 0x00
INTEGRATION_200MS = 0x01
INTEGRATION_300MS = 0x02
INTEGRATION_400MS = 0x03
INTEGRATION_500MS = 0x04
INTEGRATION_600MS = 0x05

# Gain options
GAIN_LOW = 0x00
GAIN_MED = 0x10
GAIN_HIGH = 0x20
GAIN_MAX = 0x30

class TSL2591:
    def __init__(self, i2c, gain=GAIN_MED, integration_time=INTEGRATION_100MS):
        self.i2c_device = I2CDevice(i2c, TSL2591_ADDRESS)
        self.gain = gain
        self.integration_time = integration_time
        self.enable()
        self.set_control()

    def enable(self):
        # Power on + ALS enable
        self.i2c_device.write([COMMAND_BIT | ENABLE_REG, ENABLE_POWERON | ENABLE_AEN])
        time.sleep(0.1)

    def set_control(self):
        # Set gain & integration
        self.i2c_device.write([COMMAND_BIT | CONTROL_REG, self.gain | self.integration_time])
        time.sleep(0.1)

    def _read16(self, low_reg):
        """
        Reads 16-bit little-endian value from sensor starting at low_reg
        """
        # Read 2 bytes (low, high)
        data = self.i2c_device.i2c.bus.read_i2c_block_data(self.i2c_device.address, COMMAND_BIT | low_reg, 2)
        return (data[1] << 8) | data[0]

    @property
    def full_spectrum(self):
        # C0 = full spectrum (visible + IR)
        return self._read16(C0DATAL)

    @property
    def infrared(self):
        # C1 = infrared
        return self._read16(C1DATAL)

    @property
    def visible(self):
        return self.full_spectrum - self.infrared

    @property
    def lux(self):
        c0 = float(self.full_spectrum)
        c1 = float(self.infrared)

        if c0 == 0:
            return 0.0

        # Scale counts based on integration and gain
        atime_ms = (self.integration_time + 1) * 100
        again = 1.0
        if self.gain == GAIN_LOW:
            again = 1.0
        elif self.gain == GAIN_MED:
            again = 25.0
        elif self.gain == GAIN_HIGH:
            again = 428.0
        elif self.gain == GAIN_MAX:
            again = 9876.0

        c0_scaled = c0 * (100.0 / atime_ms) / again
        c1_scaled = c1 * (100.0 / atime_ms) / again

        ratio = c1_scaled / c0_scaled

        # Lux calculation from datasheet
        if ratio <= 0.5:
            lux = (0.0304 * c0_scaled) - (0.062 * c0_scaled * (ratio ** 1.4))
        elif ratio <= 0.61:
            lux = (0.0224 * c0_scaled) - (0.031 * c1_scaled)
        elif ratio <= 0.80:
            lux = (0.0128 * c0_scaled) - (0.0153 * c1_scaled)
        elif ratio <= 1.30:
            lux = (0.00146 * c0_scaled) - (0.00112 * c1_scaled)
        else:
            lux = 0.0

        return max(lux, 0.0)