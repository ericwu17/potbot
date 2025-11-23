import time
import board
import busio
from adafruit_bme280 import basic as adafruit_bme280

# I2C setup
i2c = busio.I2C(board.SCL, board.SDA)

# Initialize the sensor
bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c, address=0x77)

# Optional: set sea-level pressure for altitude calculation
bme280.sea_level_pressure = 1013.25

while True:
    print(f"Temperature: {bme280.temperature:.2f} °C")
    print(f"Humidity: {bme280.humidity:.2f} %")
    print(f"Pressure: {bme280.pressure:.2f} hPa")
    print("-------------------------------")
    time.sleep(1)
