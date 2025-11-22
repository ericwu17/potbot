import RPi.GPIO as GPIO
import time
import utils

# Use BCM numbering
GPIO.setmode(GPIO.BCM)

PIN = utils.SOIL_PIN

# Set pin as input with pull-down resistor (adjust if needed)
GPIO.setup(PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

try:
    while True:
        value = GPIO.input(PIN)

        if value == GPIO.HIGH:
            print("not detected")
        else:
            print("detected")

        time.sleep(1)   # sample every 1 second

except KeyboardInterrupt:
    pass

finally:
    GPIO.cleanup()
