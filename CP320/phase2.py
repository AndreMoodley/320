import RPi.GPIO as GPIO
import time
import datetime

# GPIO Setup
GPIO.setmode(GPIO.BCM)

# Stepper Motor Setup
stepper_pins = [16, 20, 21, 12]
GPIO.setup(stepper_pins, GPIO.OUT)

stepper_sequence = [
    [GPIO.HIGH, GPIO.LOW, GPIO.LOW, GPIO.LOW],
    [GPIO.LOW, GPIO.HIGH, GPIO.LOW, GPIO.LOW],
    [GPIO.LOW, GPIO.LOW, GPIO.HIGH, GPIO.LOW],
    [GPIO.LOW, GPIO.LOW, GPIO.LOW, GPIO.HIGH]
]

# Ultrasonic Sensor Setup
TRIGGER_PIN = 18
ECHO_PIN = 17
GPIO.setup(TRIGGER_PIN, GPIO.OUT)
GPIO.setup(ECHO_PIN, GPIO.IN)
SPEED_OF_SOUND = 330 / 1000000.0  # Speed in m/us

# Motion Sensor Setup
MOTION_SENSOR_PIN = 25
GPIO.setup(MOTION_SENSOR_PIN, GPIO.IN)
motion_detected = False

def motion_callback(channel):
    global motion_detected
    motion_detected = not motion_detected
    print("Motion detected! Toggling motor state.")

GPIO.add_event_detect(MOTION_SENSOR_PIN, GPIO.RISING, callback=motion_callback, bouncetime=300)

def get_distance():
    """Measures distance using ultrasonic sensor"""
    GPIO.output(TRIGGER_PIN, GPIO.HIGH)
    time.sleep(0.00001)  # 10 microseconds pulse
    GPIO.output(TRIGGER_PIN, GPIO.LOW)
    
    while GPIO.input(ECHO_PIN) == 0:
        start_time = time.time()
    while GPIO.input(ECHO_PIN) == 1:
        end_time = time.time()
    
    travel_time = end_time - start_time
    distance = (SPEED_OF_SOUND * travel_time) / 2
    return distance * 100  # Convert to cm


def stepper_motor_control(delay):
    """Controls stepper motor speed based on delay"""
    for row in stepper_sequence:
        GPIO.output(stepper_pins, row)
        time.sleep(delay)


try:
    while True:
        if not motion_detected:
            distance = get_distance()
            print(f"Distance: {distance:.2f} cm")
            
            # Define speed based on distance (closer = faster, further = slower)
            if distance < 10:
                delay = 0.002  # Fastest
            elif distance < 30:
                delay = 0.005
            elif distance < 50:
                delay = 0.01
            else:
                delay = 0.02  # Slowest
            
            stepper_motor_control(delay)
        else:
            print("Motion detected! Motor is OFF.")
            time.sleep(0.5)  # Small delay to prevent excessive looping

except KeyboardInterrupt:
    print("Program stopped by user")
    GPIO.cleanup()
