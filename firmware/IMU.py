#VCC 5V pin which is Pin 4
#GND GND which is Pin 6
#SCL GPIO 3 which is Pin 5
#SDA GPIO 2 which is Pin 3

#need to run python3 IMU.py
#make sure to do sudo raspi-config 3 enable I2C
#install sudo apt update
# install sudo apt install -y pyth`on3-smbus python3-pip i2c-tools
# sudo i2cdetect -y 1 this spits 0x68
# install pip3 install mpu6050-raspberrypi


import utils

from mpu6050 import mpu6050
import time
import math

# I2C address (default for MPU6050)
sensor = mpu6050(0x68)

# Angle threshold in degrees above which we consider the "cup" fallen
FALLEN_ANGLE_DEG = 60.0  # you can adjust this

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

try:
    while True:
        accel = sensor.get_accel_data()
        temp_c = sensor.get_temp()
        angle = get_tilt_angle_deg(accel)

        print("Accel:", accel, "| Temp: {:.2f} °C | Tilt angle: {:.1f}°".format(temp_c, angle))

        if angle > FALLEN_ANGLE_DEG:
            print("plant fallen")

        time.sleep(5)  # check every 5 seconds

except KeyboardInterrupt:
    print("Exiting...")
