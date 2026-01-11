# busio/__init__.py
import smbus

class I2C:
    def __init__(self, scl=None, sda=None):
        self.bus = smbus.SMBus(1)  # Use I2C bus 1

    def writeto(self, address, buffer, stop=True):
        # first byte is register, rest is data
        reg = buffer[0]
        data = buffer[1:]
        self.bus.write_i2c_block_data(address, reg, data)

    def readfrom_into(self, address, buffer, stop=True):
        # buffer[0] should contain register to read
        reg = buffer[0]
        n = len(buffer)
        data = self.bus.read_i2c_block_data(address, reg, n)
        for i in range(len(buffer)):
            buffer[i] = data[i]