import spidev
import time
import struct

class BME280:
    def __init__(self, bus=0, device=0):
        # Open SPI
        self.spi = spidev.SpiDev()
        self.spi.open(bus, device)
        self.spi.max_speed_hz = 1000000
        self.spi.mode = 0b00  # SPI mode 0

        # BME280 SPI reads need MSB=1, writes MSB=0
        self.READ_FLAG = 0x80

        self.address = 0x76  # unused for SPI but kept for compatibility

        # Load all calibration values
        self._load_calibration()

        # Configure the sensor (normal mode, recommended settings)
        self._write_reg(0xF2, 0x01)  # humidity oversampling x1
        self._write_reg(0xF4, 0x27)  # temp + pressure oversampling x1, normal mode
        self._write_reg(0xF5, 0xA0)  # config: 1000ms standby

    # ---------------- SPI helpers ---------------- #

    def _write_reg(self, reg, value):
        # MSB=0 -> write
        self.spi.xfer2([reg & 0x7F, value])

    def _read_reg(self, reg, length=1):
        # MSB=1 -> read
        response = self.spi.xfer2([reg | self.READ_FLAG] + [0x00]*length)
        return response[1:]  # drop first byte

    # ---------------- Calibration ---------------- #

    def _load_calibration(self):
        # Read temp & pressure calibration (0x88–0xA1)
        calib = self._read_reg(0x88, 26)
        # Read humidity calibration (weirdly placed)
        calib_h1 = self._read_reg(0xA1, 1)[0]
        calib_h = self._read_reg(0xE1, 7)

        self.dig_T1, self.dig_T2, self.dig_T3 = struct.unpack_from("<HhH", bytes(calib), 0)
        self.dig_P1, self.dig_P2, self.dig_P3, self.dig_P4, self.dig_P5, self.dig_P6, self.dig_P7, self.dig_P8, self.dig_P9 = \
            struct.unpack_from("<HhHhHhHhH", bytes(calib), 6)

        self.dig_H1 = calib_h1
        self.dig_H2, self.dig_H3 = struct.unpack_from("<hB", bytes(calib_h), 0)
        e4 = calib_h[3]
        e5 = calib_h[4]
        e6 = calib_h[5]
        self.dig_H4 = (e4 << 4) | (e5 & 0x0F)
        self.dig_H5 = (e6 << 4) | (e5 >> 4)
        self.dig_H6 = struct.unpack_from("b", bytes([calib_h[6]]))[0]

    # ---------------- Raw data read ---------------- #

    def _read_raw(self):
        data = self._read_reg(0xF7, 8)
        # Pressure
        adc_p = (data[0] << 12) | (data[1] << 4) | (data[2] >> 4)
        # Temperature
        adc_t = (data[3] << 12) | (data[4] << 4) | (data[5] >> 4)
        # Humidity
        adc_h = (data[6] << 8) | data[7]
        return adc_t, adc_p, adc_h

    # ---------------- Compensation formulas ---------------- #

    def read_temperature(self):
        adc_t, _, _ = self._read_raw()
        var1 = (adc_t / 16384.0 - self.dig_T1 / 1024.0) * self.dig_T2
        var2 = (((adc_t / 131072.0 - self.dig_T1 / 8192.0) ** 2) * self.dig_T3)
        self.t_fine = int(var1 + var2)
        temp = (var1 + var2) / 5120.0
        return temp

    def read_pressure(self):
        _, adc_p, _ = self._read_raw()
        self.read_temperature()  # must update t_fine first

        var1 = self.t_fine / 2.0 - 64000.0
        var2 = var1 * var1 * self.dig_P6 / 32768.0
        var2 = var2 + var1 * self.dig_P5 * 2.0
        var2 = var2 / 4.0 + self.dig_P4 * 65536.0
        var1 = (self.dig_P3 * var1 * var1 / 524288.0 + self.dig_P2 * var1) / 524288.0
        var1 = (1.0 + var1 / 32768.0) * self.dig_P1

        if var1 == 0:
            return 0  # avoid division by zero

        p = 1048576.0 - adc_p
        p = ((p - var2 / 4096.0) * 6250.0) / var1
        var1 = self.dig_P9 * p * p / 2147483648.0
        var2 = p * self.dig_P8 / 32768.0
        p = p + (var1 + var2 + self.dig_P7) / 16.0
        return p / 100.0  # hPa

    def read_humidity(self):
        _, _, adc_h = self._read_raw()
        self.read_temperature()

        h = self.t_fine - 76800.0
        h = (adc_h - (self.dig_H4 * 64.0 + self.dig_H5 / 16384.0 * h)) * \
            (self.dig_H2 / 65536.0 * (1.0 + self.dig_H6 / 67108864.0 * h * (1.0 + self.dig_H3 / 67108864.0 * h)))
        h = h * (1.0 - self.dig_H1 * h / 524288.0)
        h = max(0, min(100, h))
        return h
