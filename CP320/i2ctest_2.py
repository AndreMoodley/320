import smbus
import time
address = 0x48
A0 = 0x40 # Photoresistor - the number goes from 98 to 250 range after covering with finger
            #             - when light is added number increases a lot too
A1 = 0x41           # When thumb is covvering number drops from 975 to 935
A2 = 0x42 
A3 = 0x43  # potentiometer  -  number starts at 0 and can be adjusted up to 3+, 0.013 was the lowest adjustment made
A4 = 0x44 # Sensor - starts at 3; when covered number drops to 1
bus = smbus.SMBus(1)
while True:
    bus.write_byte(address,A4)
    value = bus.read_byte(address)
    print("AOUT:%1.3f  " %(value*3.3/255))
    time.sleep(0.1)
