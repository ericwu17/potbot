class MockTSL2591:
    @property
    def lux(self): return 123.45
    @property
    def visible(self): return 200
    @property
    def infrared(self): return 50
    @property
    def full_spectrum(self): return 250

sensor = MockTSL2591()
print(sensor.lux)


