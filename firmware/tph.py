from bme280 import BME280

# Create sensor
bme280 = BME280(address=0x77)

# Read values
temp, pres, hum = bme280.read()

print("\nTemperature: %0.1f C" % temp)
print("Humidity: %0.1f %%" % hum)
print("Pressure: %0.1f hPa" % pres)