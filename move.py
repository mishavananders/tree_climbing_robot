import board
import time
import pulseio
from adafruit_servokit import ServoKit
import skeleton
import control
import robot

# Set channels to the number of servo channels on your kit.
# 8 for FeatherWing, 16 for Shield/HAT/Bonnet.
kit = ServoKit(channels=8)

S0=kit.continuous_servo[0]
A0=pulseio.PulseIn(board.A0, maxlen=250, idle_state=True)
L0=skeleton.leg(S0, A0, -1)

S1=kit.continuous_servo[1]
A1=pulseio.PulseIn(board.A1, maxlen=250, idle_state=True)
L1=skeleton.leg(S1, A1, 1)

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
L2=skeleton.leg(S2, A2, -1)

S3=kit.continuous_servo[3]
A3=pulseio.PulseIn(board.A3, maxlen=250, idle_state=True)
L3=skeleton.leg(S3, A3, 1)

tail = None

legs = [L0,L1,L2,L3]

test = robot.robot(legs,tail)

test.stop()
time.sleep(5)
test.set_speed(0.25)
time.sleep(5)
test.stop()
