import config
import time
import RPi.GPIO as GPIO
from utils import MOTOR_PIN

WATERING_DURATION_SECONDS = 2

def initialize_command_handler():
    if config.ENABLE_RECEIVING_COMMANDS:
        GPIO.setup(MOTOR_PIN, GPIO.OUT)
        GPIO.output(MOTOR_PIN, GPIO.HIGH) # our relay is active LOW

def handle_command(command):
    if command == "WATER":
        print("Handling command: WATER.")
        GPIO.output(MOTOR_PIN, GPIO.LOW)
        time.sleep(WATERING_DURATION_SECONDS)
        GPIO.output(MOTOR_PIN, GPIO.HIGH)
        print("Done handling command: WATER.")
    else:
        print(f"Warning: Unknown command received: {command}")
