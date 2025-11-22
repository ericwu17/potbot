import time
import board
import busio
import digitalio
from adafruit_bme280 import basic as adafruit_bme280

# SPI setup
spi = busio.SPI(board.SCK, board.MOSI, board.MISO)

# Chip select on CE0 (GPIO8)
cs = digitalio.DigitalInOut(board.CE0)
cs.direction = digitalio.Direction.OUTPUT

# Initialize the sensor
bme280 = adafruit_bme280.Adafruit_BME280_SPI(spi, cs)

# Optional: set sea-level pressure for altitude calc
bme280.sea_level_pressure = 1013.25

while True:
    print(f"Temperature: {bme280.temperature:.2f} Celsius")
    print(f"Humidity: {bme280.humidity:.2f} %")
    print(f"Pressure: {bme280.pressure:.2f} hPa")
    print("-------------------------------")
    time.sleep(1)
