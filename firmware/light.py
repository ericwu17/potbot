import time
import board
import busio
import adafruit_tsl2591

# Initialize I2C (Pi 4 uses bus 1)
i2c = busio.I2C(board.SCL, board.SDA)

# Initialize sensor
sensor = adafruit_tsl2591.TSL2591(i2c)

# Recommended defaults
sensor.gain = adafruit_tsl2591.GAIN_MED
sensor.integration_time = adafruit_tsl2591.INTEGRATIONTIME_100MS

print("TSL2591 initialized on Raspberry Pi 4")

while True:
    try:
        print(f"Lux: {sensor.lux:.2f}")
        print(f"Visible: {sensor.visible}")
        print(f"Infrared: {sensor.infrared}")
        print(f"Full Spectrum: {sensor.full_spectrum}")
        print("-" * 35)
    except TypeError:
        # Happens if sensor is saturated
        print("Sensor saturated — reduce gain or integration time")

    time.sleep(1)


