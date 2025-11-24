from bme280 import BME280

# Create sensor
bme280 = BME280(address=0x77)

# Read values
temp, pres, hum = bme280.read()

print("\nTemperature: %0.1f C" % temp)
print("Humidity: %0.1f %%" % hum)
print("Pressure: %0.1f hPa" % pres)

# Approx altitude calculation (same as Adafruit)
sea_level_pressure = 1013.4  # hPa

# Avoid divide-by-zero
if pres > 0:
    altitude = 44330 * (1.0 - (pres / sea_level_pressure) ** (1 / 5.255))
else:
    altitude = 0

print("Altitude = %0.2f meters" % altitude)