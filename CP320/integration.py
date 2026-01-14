import RPi.GPIO as GPIO
import time
import datetime
import pigpio

# Pin setup
GPIO.setmode(GPIO.BCM)
TRIGGER_PIN = 18
ECHO_PIN = 17
SERVO_PIN = 27
HIGH_TIME = 0.1
LOW_TIME = 1 - HIGH_TIME
SPEED_OF_SOUND = 34300 / 2  # cm per second divided by 2

GPIO.setup(TRIGGER_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)
pi = pigpio.pi()


def get_distance():
    GPIO.output(TRIGGER_PIN, True)
    time.sleep(0.00001)
    GPIO.output(TRIGGER_PIN, False)

    start_time = time.time()
    stop_time = time.time()

    while GPIO.input(ECHO_PIN) == 0:
        start_time = time.time()

    while GPIO.input(ECHO_PIN) == 1:
        stop_time = time.time()

    elapsed_time = stop_time - start_time
    distance = (elapsed_time * SPEED_OF_SOUND)  # Convert to cm
    return distance


try:
    while True:
        dist = get_distance()
        print(f"Distance: {dist:.1f} cm")

        if dist < 10:
            pi.set_servo_pulsewidth(SERVO_PIN, 1000)  # Move to 0 degrees
        elif dist > 30:
            pi.set_servo_pulsewidth(SERVO_PIN, 2000)  # Move to 180 degrees
        else:
            pi.set_servo_pulsewidth(SERVO_PIN, 1500)  # Neutral (90 degrees)

        time.sleep(0.5)

except KeyboardInterrupt:
    pi.set_servo_pulsewidth(SERVO_PIN, 0)  # Turn off servo
    GPIO.cleanup()
    pi.stop()
