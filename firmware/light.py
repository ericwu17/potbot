import time
import board
import busio
import adafruit_tsl2591

i2c = busio.I2C(board.SCL, board.SDA)
sensor = adafruit_tsl2591.TSL2591(i2c)

while True:
    print("Lux:", sensor.lux)
    print("Visible:", sensor.visible)
    print("Infrared:", sensor.infrared)
    print("Full Spectrum:", sensor.full_spectrum)
    print("-" * 30)
    time.sleep(1)


