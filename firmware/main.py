import requests
import sys
import os
import time
import RPi.GPIO as GPIO

from utils import check_internet_connection, check_api_connection, check_api_auth, load_environment_variables
import utils
from potbot_requests import make_api_request
import sensors
import command_handler
import sensors
import config
import camera


def main():
    env_vars = load_environment_variables()
    if env_vars is None:
        print("Exiting due to error loading environment variables.")
        sys.exit(1)

    plant_id = utils.ENV_VARS["plant_id"]


    print(f"Starting potbot firmware as plant_id `{plant_id}`")
    
    print("Checking internet connection...")
    if check_internet_connection():
        print("Internet connection OK.")
    else:
        print("Error with check_internet_connection.")
        sys.exit(1)
    
    print("Checking API connection...")
    if check_api_connection():
        print("API connection OK.")
    else:
        print("Error with check_api_connection")
        sys.exit(1)
    
    print("Checking API authentication...")
    if check_api_auth():
        print("API authentication OK.")
    else:
        print("Error with check_api_auth")
        sys.exit(1)
    
    print("================================================================================")
    print("Starting main loop now.")
    print("================================================================================")
    main_loop()

def main_loop():
    last_command_poll = 0
    last_sensor_log = 0
    last_tip_check = 0
    last_tip_notification_sent = 0
    
    COMMAND_POLL_INTERVAL = 2  # seconds
    SENSOR_LOG_INTERVAL = 60   # seconds
    TIP_CHECK_INTERVAL = 1     # seconds
    TIP_NOTIFICATION_COOLDOWN=86400 # seconds


    GPIO.setmode(GPIO.BCM)
    camera.initialize_camera()
    command_handler.initialize_command_handler()
    sensors.initialize_sensors()


    while True:
        current_time = time.time()

        if config.ENABLE_RECEIVING_COMMANDS:
            if current_time - last_command_poll >= COMMAND_POLL_INTERVAL:
                try:
                    response = make_api_request('/fetch_commands', method='GET')
                    commands = response.json()
                    
                    if commands and isinstance(commands, list):
                        for command in commands:
                            command_handler.handle_command(command)
                            
                except Exception as e:
                    print(f"Error polling commands: {e}")
                
                last_command_poll = current_time

        if config.ENABLE_SENSOR_LOGGING:
            if current_time - last_sensor_log >= SENSOR_LOG_INTERVAL:
                try:
                    # Read and log moisture
                    moisture_value = sensors.read_moisture()
                    make_api_request(
                        '/plant_log',
                        method='POST',
                        json={'logType': 'moisture', 'logValue': moisture_value}
                    )
                    
                    # Read and log light
                    light_value = sensors.read_light()
                    make_api_request(
                        '/plant_log',
                        method='POST',
                        json={'logType': 'light', 'logValue': light_value}
                    )
                    
                    # Read and log temperature
                    temp_value = sensors.read_temp()
                    make_api_request(
                        '/plant_log',
                        method='POST',
                        json={'logType': 'temp', 'logValue': temp_value}
                    )

                    # Read and log humidity
                    humidity_value = sensors.read_humidity()
                    make_api_request(
                        '/plant_log',
                        method='POST',
                        json={'logType': 'humidity', 'logValue': humidity_value}
                    )

                    value_summary = {
                        "moisture": moisture_value,
                        "light": light_value,
                        "temp": temp_value,
                        "humidity": humidity_value
                    }

                    print(f"sensor values: {value_summary}")
                    
                except Exception as e:
                    print(f"Error logging sensor data: {e}")
                
                last_sensor_log = current_time
        
        if config.ENABLE_FALL_NOTIFICATIONS:
            if current_time - last_tip_check >= TIP_CHECK_INTERVAL:
                try:
                    if sensors.is_tipped() and current_time - last_tip_notification_sent >= TIP_NOTIFICATION_COOLDOWN:
                        make_api_request(
                            '/plant_notify',
                            method='POST',
                            json={'notificationType': 'FALLEN'}
                        )
                        print("Plant tip detected - notification sent")
                        last_tip_notification_sent = current_time
                        
                except Exception as e:
                    print(f"Error checking tip sensor: {e}")
                
                last_tip_check = current_time
            

        if config.ENABLE_CAT_DETECTION:
            camera.check_for_cats()

        # small wait (prevent busy loop)
        time.sleep(0.1)

if __name__ == "__main__":
    try:
        main()
    finally:
        GPIO.cleanup()
