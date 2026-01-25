# Write your code here :-)
# Write your code here :-)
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
L0=skeleton.leg(S0, A0, -1, 214)

S1=kit.continuous_servo[1]
A1=pulseio.PulseIn(board.A1, maxlen=250, idle_state=True)
L1=skeleton.leg(S1, A1, 1, 237)

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
L2=skeleton.leg(S2, A2, -1, 305)

S3=kit.continuous_servo[3]
A3=pulseio.PulseIn(board.A3, maxlen=250, idle_state=True)
L3=skeleton.leg(S3, A3, 1, 235)

tail = None

legs = [L0,L1,L2,L3]

test = robot.robot(legs,tail)

time.sleep(0.1)
for leg in legs :
    control.set_speed(leg,0.025) #move all legs at same throttle
for trial in range(60) : #measure 60 times
    current = [control.get_position(leg) for leg in legs] #record measure
    print("%d, %g, %g, %g, %g"%(trial,current[0],current[1],current[2],current[3])) #print measure
    time.sleep(0.1)
for leg in legs :
    control.set_speed(leg,0) #stop once complete
