class I2CDevice:
    def __init__(self, i2c, address):
        self.i2c = i2c
        self.address = address

    def write(self, buf):
        self.i2c.writeto(self.address, buf)

    def readinto(self, buf):
        self.i2c.readfrom_into(self.address, buf)