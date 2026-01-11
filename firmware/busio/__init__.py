# busio/__init__.py
import smbus

class I2C:
    def __init__(self, scl, sda):
        self.bus = smbus.SMBus(1)  # Raspberry Pi I2C bus 1

    def writeto(self, address, buffer, stop=True):
        self.bus.write_i2c_block_data(address, buffer[0], buffer[1:])

    def readfrom_into(self, address, buffer, stop=True):
        read_data = self.bus.read_i2c_block_data(address, 0, len(buffer))
        for i in range(len(buffer)):
            buffer[i] = read_data[i]
