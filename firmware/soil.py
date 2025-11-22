import RPi.GPIO as GPIO
import time

# Use BCM numbering
GPIO.setmode(GPIO.BCM)

PIN = 21

# Set pin as input with pull-down resistor (adjust if needed)
GPIO.setup(PIN, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

try:
    while True:
        value = GPIO.input(PIN)

        if value == GPIO.HIGH:
            print("detected")
        else:
            print("not detected")

        time.sleep(1)   # sample every 1 second

except KeyboardInterrupt:
    pass

finally:
    GPIO.cleanup()
