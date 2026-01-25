import board
import time
import pulseio
from adafruit_servokit import ServoKit
from simple_pid import PID
import skeleton
import control
import robot

# Set channels to the number of servo channels on your kit.
# 8 for FeatherWing, 16 for Shield/HAT/Bonnet.
kit = ServoKit(channels=8)

def angle_clip(angle):
    if angle > 0:
        if angle > 180:
            return angle - 360
    else:
        if angle < -180:
            return angle + 360
    return angle

S0=kit.continuous_servo[0]
A0=pulseio.PulseIn(board.A0, maxlen=250, idle_state=True)
P0=PID(0, 0.5, 0, setpoint=270)
P0.output_limits = (-1,1)
P0.error_map = angle_clip
L0=skeleton.leg(S0, A0, P0, -1)

S1=kit.continuous_servo[1]
A1=pulseio.PulseIn(board.A1, maxlen=250, idle_state=True)
P1=PID(0, 0.5, 0, setpoint=270)
P1.output_limits = (-1,1)
P1.error_map = angle_clip
L1=skeleton.leg(S1, A1, P1, 1)

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
P2=PID(0, 0.5, 0, setpoint=270)
P2.output_limits = (-1,1)
P2.error_map = angle_clip
L2=skeleton.leg(S2, A2, P2, -1)

S3=kit.continuous_servo[3]
A3=pulseio.PulseIn(board.A3, maxlen=250, idle_state=True)
P3=PID(0, 0.5, 0, setpoint=270)
P3.output_limits = (-1,1)
P3.error_map = angle_clip
L3=skeleton.leg(S3, A3, P3, 1)

tail = None

legs = [L0,L1,L2,L3]

test = robot.robot(legs,tail)

test.stop()
time.sleep(5)
test.set_speed(0.25)
time.sleep(5)
test.stop()
