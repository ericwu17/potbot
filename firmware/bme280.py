# Pure Python BME280 driver (Python 3.7 compatible)
# No external dependencies except smbus
# Works with Raspberry Pi I2C

import time
import smbus

BME280_I2C_ADDR = 0x76  # Change to 0x77 if needed

class BME280:
    def __init__(self, address=BME280_I2C_ADDR, busnum=1):
        self.bus = smbus.SMBus(busnum)
        self.address = address
        self.dig_T1 = 0
        self.dig_T2 = 0
        self.dig_T3 = 0
        self.dig_P1 = 0
        self.dig_P2 = 0
        self.dig_P3 = 0
        self.dig_P4 = 0
        self.dig_P5 = 0
        self.dig_P6 = 0
        self.dig_P7 = 0
        self.dig_P8 = 0
        self.dig_P9 = 0
        self.dig_H1 = 0
        self.dig_H2 = 0
        self.dig_H3 = 0
        self.dig_H4 = 0
        self.dig_H5 = 0
        self.dig_H6 = 0
        self.t_fine = 0

        self._load_calibration()
        self.bus.write_byte_data(self.address, 0xF2, 0x01)
        self.bus.write_byte_data(self.address, 0xF4, 0x27)
        self.bus.write_byte_data(self.address, 0xF5, 0xA0)

    def _load_calibration(self):
        calib = self.bus.read_i2c_block_data(self.address, 0x88, 24)
        self.dig_T1 = calib[1] << 8 | calib[0]
        self.dig_T2 = self._to_signed(calib[3] << 8 | calib[2])
        self.dig_T3 = self._to_signed(calib[5] << 8 | calib[4])

        self.dig_P1 = calib[7] << 8 | calib[6]
        self.dig_P2 = self._to_signed(calib[9] << 8 | calib[8])
        self.dig_P3 = self._to_signed(calib[11] << 8 | calib[10])
        self.dig_P4 = self._to_signed(calib[13] << 8 | calib[12])
        self.dig_P5 = self._to_signed(calib[15] << 8 | calib[14])
        self.dig_P6 = self._to_signed(calib[17] << 8 | calib[16])
        self.dig_P7 = self._to_signed(calib[19] << 8 | calib[18])
        self.dig_P8 = self._to_signed(calib[21] << 8 | calib[20])
        self.dig_P9 = self._to_signed(calib[23] << 8 | calib[22])

        self.dig_H1 = self.bus.read_byte_data(self.address, 0xA1)

        calib_h = self.bus.read_i2c_block_data(self.address, 0xE1, 7)
        self.dig_H2 = self._to_signed(calib_h[1] << 8 | calib_h[0])
        self.dig_H3 = calib_h[2]
        self.dig_H4 = self._to_signed((calib_h[3] << 4) | (calib_h[4] & 0x0F))
        self.dig_H5 = self._to_signed((calib_h[5] << 4) | (calib_h[4] >> 4))
        self.dig_H6 = self._to_signed(calib_h[6])

    def _to_signed(self, n):
        return n - 65536 if n > 32767 else n

    def read(self):
        data = self.bus.read_i2c_block_data(self.address, 0xF7, 8)
        adc_p = (data[0] << 12) | (data[1] << 4) | (data[2] >> 4)
        adc_t = (data[3] << 12) | (data[4] << 4) | (data[5] >> 4)
        adc_h = (data[6] << 8) | data[7]

        temp = self._compensate_temp(adc_t) / 100.0
        pres = self._compensate_pres(adc_p) / 100.0
        humi = self._compensate_humi(adc_h) / 1024.0
        return temp, pres, humi

    def _compensate_temp(self, adc_T):
        var1 = (((adc_T >> 3) - (self.dig_T1 << 1)) * self.dig_T2) >> 11
        var2 = (((((adc_T >> 4) - self.dig_T1) * ((adc_T >> 4) - self.dig_T1)) >> 12) * self.dig_T3) >> 14
        self.t_fine = var1 + var2
        T = (self.t_fine * 5 + 128) >> 8
        return T

    def _compensate_pres(self, adc_P):
        var1 = self.t_fine - 128000
        var2 = var1 * var1 * self.dig_P6
        var2 = var2 + ((var1 * self.dig_P5) << 17)
        var2 = var2 + (self.dig_P4 << 35)
        var1 = ((var1 * var1 * self.dig_P3) >> 8) + ((var1 * self.dig_P2) << 12)
        var1 = (((1 << 47) + var1) * self.dig_P1) >> 33
        if var1 == 0:
            return 0
        p = 1048576 - adc_P
        p = (((p << 31) - var2) * 3125) // var1
        var1 = (self.dig_P9 * (p >> 13) * (p >> 13)) >> 25
        var2 = (self.dig_P8 * p) >> 19
        p = ((p + var1 + var2) >> 8) + (self.dig_P7 << 4)
        return p

    def _compensate_humi(self, adc_H):
        v_x1 = self.t_fine - 76800
        v_x1 = (((((adc_H << 14) - (self.dig_H4 << 20) -
                   (self.dig_H5 * v_x1)) + 16384) >> 15) *
                (((((((v_x1 * self.dig_H6) >> 10) * (((v_x1 *
                   self.dig_H3) >> 11) + 32768)) >> 10) + 2097152) *
                   self.dig_H2 + 8192) >> 14))
        v_x1 = v_x1 - (((((v_x1 >> 15) * (v_x1 >> 15)) >> 7) *
                        self.dig_H1) >> 4)
        v_x1 = max(v_x1, 0)
        v_x1 = min(v_x1, 419430400)
        h = v_x1 >> 12
        return h
