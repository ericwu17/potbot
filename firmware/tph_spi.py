from bme280spi import BME280

sensor = BME280(bus=0, device=0)  # SPI0 CE0

print("Temperature:", sensor.read_temperature(), "C")
print("Humidity:", sensor.read_humidity(), "%")
print("Pressure:", sensor.read_pressure(), "hPa")
