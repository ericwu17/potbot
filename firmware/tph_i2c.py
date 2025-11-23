import time
from smbus2 import smbus2
from bme280 import BME280

bus = SMBus(1)
bme280 = BME280(i2c_dev = bus)
bme280.setup(mode="forced")

while True:
    temperature = bme280.get_temperature()
    print(f"{temperature:05.2f} C")
    time.sleep(3)
