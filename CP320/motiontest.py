import RPi.GPIO as GPIO
import time

PIR_SENSOR_PIN = 25  # Updated to GPIO25

GPIO.setmode(GPIO.BCM)
GPIO.setup(PIR_SENSOR_PIN, GPIO.IN)

time.sleep(2)  # Short delay before adding event detection

def motion_detected(channel):
    print("Motion Detected!")

GPIO.add_event_detect(PIR_SENSOR_PIN, GPIO.RISING, callback=motion_detected)

try:
    print("Motion sensor initialized on GPIO25. Waiting for motion...")
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Exiting...")
    GPIO.cleanup()
