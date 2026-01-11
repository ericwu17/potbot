import time

# Try to import real sensor libraries
try:
    import board
    import busio
    import adafruit_tsl2591

    # Create I2C bus and sensor (works on Pi)
    i2c = busio.I2C(board.SCL, board.SDA)
    sensor = adafruit_tsl2591.TSL2591(i2c)

    def read_lux():
        lux = sensor.lux
        return lux if lux is not None else 0

    def read_visible():
        return sensor.visible

    def read_infrared():
        return sensor.infrared

    def read_full_spectrum():
        return sensor.full_spectrum

    print("Running on Raspberry Pi with TSL2591 sensor!")

# If import fails, use a mock sensor (for your PC)
except (ImportError, RuntimeError):
    print("Running on PC — using mock sensor")

    class MockTSL2591:
        @property
        def lux(self):
            return 123.45
        @property
        def visible(self):
            return 200
        @property
        def infrared(self):
            return 50
        @property
        def full_spectrum(self):
            return 250

    sensor = MockTSL2591()

    def read_lux():
        return sensor.lux
    def read_visible():
        return sensor.visible
    def read_infrared():
        return sensor.infrared
    def read_full_spectrum():
        return sensor.full_spectrum

# Main loop
while True:
    print("Lux:", read_lux())
    print("Visible:", read_visible())
    print("Infrared:", read_infrared())
    print("Full Spectrum:", read_full_spectrum())
    print("-" * 30)
    time.sleep(1)


