#VCC 5V pin which is Pin 4
#GND GND which is Pin 6
#SCL GPIO 3 which is Pin 5
#SDA GPIO 2 which is Pin 3

#need to run python3 IMU.py
#make sure to do sudo raspi-config 3 enable I2C
#install sudo apt update
# install sudo apt install -y python3-smbus python3-pip i2c-tools
# sudo i2cdetect -y 1 this spits 0x68
# install pip3 install mpu6050-raspberrypi


import utils

from mpu6050 import mpu6050
sensor = mpu6050(0x68)
while (1):
    accelerometer_data = sensor.get_accel_data()
    temp = sensor.get_temp()
    gyro_data = sensor.get_gyro_data()
    print("Acceleration")
    print("-----------------")
    print(accelerometer_data)
    print("-----------------")
    print("Temperatue")
    print("-----------------")
    print(temp)
    print("-----------------")
    print("Gyro data")
    print("-----------------")
    print(gyro_data)
    print("-----------------")