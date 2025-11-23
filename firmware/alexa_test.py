import board
import busio
import digitalio

spi = busio.SPI(board.SCK, board.MOSI, board.MISO)
cs = digitalio.DigitalInOut(board.CE0)
cs.direction = digitalio.Direction.OUTPUT

# Wait for SPI to lock
while not spi.try_lock():
    pass

spi.configure(baudrate=1000000, phase=0, polarity=0)

cs.value = False
spi.write(bytes([0xD0 | 0x80]))  # read command
result = bytearray(1)
spi.readinto(result)
cs.value = True

spi.unlock()

print("Chip ID:", hex(result[0]))