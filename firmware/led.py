# This is a script for controlling the built-in "ACT" green led on the raspberry pi 4.
# See https://raspberrypi.stackexchange.com/questions/103794/is-there-any-built-in-led-connected-with-gpio-pin

import subprocess

def init():
    print("initializing LED.")
    subprocess.run(["echo gpio | sudo tee /sys/class/leds/led0/trigger"], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def setLED(val):
    if val:
        subprocess.run(["echo 1 | sudo tee /sys/class/leds/led0/brightness"], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    else:
        subprocess.run(["echo 0 | sudo tee /sys/class/leds/led0/brightness"], shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

init()

if __name__ == "__main__":
    import time
    print("starting LED test")

    for _ in range(10):
        time.sleep(1)
        print("turning on.")
        setLED(1)
        time.sleep(1)
        print("turning off.")
        setLED(0)