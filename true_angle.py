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
L0=skeleton.leg(S0, A0, side=-1, offset=214) #set zero offset; what feedback value corresponds to the 0 (forwardmost) position

S1=kit.continuous_servo[1]
A1=pulseio.PulseIn(board.A1, maxlen=250, idle_state=True)
L1=skeleton.leg(S1, A1, side=1, offset = 237) #""

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
L2=skeleton.leg(S2, A2, side=-1, offset = 305) #""

S3=kit.continuous_servo[3]
A3=pulseio.PulseIn(board.A3, maxlen=250, idle_state=True)
L3=skeleton.leg(S3, A3, side=1, offset = 235) #""

tail = None

legs = [L0,L1,L2,L3]

test = robot.robot(legs,tail)

time.sleep(0.1)
for trial in range(20) : #run 20 times
    current = [control.get_position(leg) for leg in legs] #record angle measurements for the legs
    print("%d, %g, %g, %g, %g"%(trial,current[0],current[1],current[2],current[3])) #print measurements
    time.sleep(0.1)
