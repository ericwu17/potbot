import random
import RPi.GPIO as GPIO
from mpu6050 import mpu6050
from bme280 import BME280
import busio
import adafruit_tsl2591

import Adafruit_ADS1x15
import board
import time
import math

import utils
import config

i2c = busio.I2C(board.SCL, board.SDA)
sensor = adafruit_tsl2591.TSL2591(i2c)


IMU_sensor = None
BME_sensor = None
adc = None
ADC_GAIN = 1
light_sensor = None

def initialize_sensors():
    global IMU_sensor
    global BME_sensor
    global adc
    global light_sensor


    if config.ENABLE_SENSOR_LOGGING or config.ENABLE_FALL_NOTIFICATIONS:
        IMU_sensor = mpu6050(utils.IMU_ADDR)
        adc = Adafruit_ADS1x15.ADS1115(busnum=1)
        i2c = busio.I2C(board.SCL, board.SDA)
        sensor = adafruit_tsl2591.TSL2591(i2c)
    if config.ENABLE_SENSOR_LOGGING:
        GPIO.setup(utils.SOIL_PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
        BME_sensor = BME280(address=utils.TEMP_ADDR)

# this function gets the angle of IMU
def get_tilt_angle_deg(accel):
    """
    Compute the tilt angle between the gravity vector and the sensor's Z axis.
    accel: dict with 'x', 'y', 'z' in units of g.
    Returns angle in degrees.
    """
    ax = accel['x']
    ay = accel['y']
    az = accel['z']

    # Magnitude of acceleration vector
    mag = math.sqrt(ax*ax + ay*ay + az*az)
    if mag == 0:
        return 0.0

    # cos(theta) = az / |a|, clamp to [-1, 1] for safety
    cos_theta = max(-1.0, min(1.0, az / mag))
    angle_rad = math.acos(cos_theta)
    angle_deg = math.degrees(angle_rad)
    return angle_deg
def read_moisture():
    return adc.read_adc(0, gain=ADC_GAIN)



def read_water_tank(): #checks to see if water tank is empty
    PIN = utils.SOIL_PIN

    # Set pin as input with pull-down resistor (adjust if needed)
    GPIO.setup(PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

    PIN = utils.SOIL_PIN
    value = GPIO.input(PIN)
    if value == GPIO.HIGH:
        return 0  # no water detected
    else:
        return 1  # water detected

def read_light():
    # TODO: implement actual sensor logic

    # for now, return a random number
    return light_sensor.lux

def read_temp():
    global BME_sensor
    temp, pres, hum = BME_sensor.read()
    temp_celsius = temp
    return 32 + (temp_celsius * 1.8)  #return the value in Fahrenheit

def read_humidity():
    global BME_sensor
    temp, pres, hum = BME_sensor.read()
    return hum



def is_tipped():
    # I2C address (default for MPU6050)
    global IMU_sensor
    sensor = IMU_sensor

    # Angle threshold in degrees above which we consider the "cup" fallen
    FALLEN_ANGLE_DEG = 60.0  # you can adjust this
    try:
        while True:
            accel = sensor.get_accel_data()
            temp_c = sensor.get_temp()
            angle = get_tilt_angle_deg(accel)

            #print("Accel:", accel, "| Temp: {:.2f} °C | Tilt angle: {:.1f}°".format(temp_c, angle))

            if angle > FALLEN_ANGLE_DEG:
                print("plant fallen")
                return True #plant has fallen
            else:
                return False #plant not fallen

            #time.sleep(5)  # check every 5 seconds
    except KeyboardInterrupt:
        print("Exiting...")

def temperature_from_IMU():
    global IMU_sensor
    sensor = IMU_sensor
    temp_c = sensor.get_temp()
    return temp_c


