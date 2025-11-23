import time
from smbus2 import SMBus
from bme280 import BME280

# Use I2C bus 1
bus = SMBus(1)
bme280 = BME280(i2c_dev=bus)

while True:
    temperature = bme280.get_temperature()
    pressure = bme280.get_pressure()
    humidity = bme280.get_humidity()
    
    print(f"Temperature: {temperature:.2f} °C")
    print(f"Pressure: {pressure:.2f} hPa")
    print(f"Humidity: {humidity:.2f} %")
    print("-------------------------------")
    time.sleep(3)

