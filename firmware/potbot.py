#!/usr/bin/env python3
import serial
import time
import subprocess
import RPi.GPIO as GPIO

# -------------------------------
# Configuration
# -------------------------------
SERIAL_PORT = '/dev/serial0'  # WonderEcho UART
BAUD_RATE = 9600
PUMP_GPIO = 17                 # GPIO pin connected to relay
DEFAULT_WATER_DURATION = 5     # seconds

# -------------------------------
# GPIO Setup
# -------------------------------
GPIO.setmode(GPIO.BCM)
GPIO.setup(PUMP_GPIO, GPIO.OUT)
GPIO.output(PUMP_GPIO, GPIO.LOW)  # Ensure pump is off initially

# -------------------------------
# Helper functions
# -------------------------------
def speak(text):
    """Use espeak to say something."""
    subprocess.run(f'espeak "{text}" --stdout | aplay -D plughw:0,0', shell=True)

def water_plant(duration=DEFAULT_WATER_DURATION):
    """Activate the pump for a given number of seconds."""
    print(f"[INFO] Watering plant for {duration} seconds...")
    GPIO.output(PUMP_GPIO, GPIO.HIGH)
    time.sleep(duration)
    GPIO.output(PUMP_GPIO, GPIO.LOW)
    print("[INFO] Done watering.")

# -------------------------------
# Serial Setup
# -------------------------------
ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
time.sleep(1)

print("[INFO] PotBot is listening for voice commands...")
print("Say 'HELLO' or 'WATER THE PLANT'...")

# -------------------------------
# Main loop
# -------------------------------
try:
    while True:
        line = ser.readline().decode(errors='ignore').strip()
        if not line:
            continue
        print("[RAW]", line)

        # Wake word
        if "HELLO" in line.upper():
            speak("HELLO")

        # Watering command
        elif "WATER THE PLANT" in line.upper():
            speak("WATERING THE PLANT")
            water_plant(DEFAULT_WATER_DURATION)

except KeyboardInterrupt:
    print("\n[INFO] Exiting PotBot...")

finally:
    GPIO.cleanup()
    ser.close()
