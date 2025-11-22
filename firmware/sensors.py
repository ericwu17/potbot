import random
import RPi.GPIO as GPIO
import utils


def read_moisture():
    PIN = utils.SOIL_PIN
    value = GPIO.input(PIN)
    if value == GPIO.HIGH:
        return 0  # no water detected
    else:
        return 1  # water detected

def read_light():
    # TODO: implement actual sensor logic

    # for now, return a random number
    return random.uniform(0, 100)

def read_temp():
    # TODO: implement actual sensor logic

    # for now, return a random number
    return random.uniform(0, 100)


def is_tipped():
    # TODO: implement actual sensor logic
    return False