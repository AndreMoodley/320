import smbus
import time
address = 0x48
A0 = 0x40 # Photoresistor
A1 = 0x41 # thermistor
A2 = 0x42 
A3 = 0x43 # potentiometer
bus = smbus.SMBus(1)
while True:
    bus.write_byte(address,A0)
    value = bus.read_byte(address)
    print(value)
    time.sleep(0.1)
