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

output_limit = 1
tau = 0.06 #signal delay time (s)
Kw = 3742 #slope of dgs/s versus throttle input
Kp = 0.236/Kw/tau
Ki = 0.0228/Kw/tau/tau
Kd = 0.0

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
P0=PID(Kp, Ki, Kd, setpoint=270)
P0.output_limits = (-output_limit,output_limit)
P0.error_map = angle_clip
L0=skeleton.leg(S0, A0, P0, -1, 214, 180)

S1=kit.continuous_servo[1]
A1=pulseio.PulseIn(board.A1, maxlen=250, idle_state=True)
P1=PID(Kp, Ki, Kd, setpoint=270)
P1.output_limits = (-output_limit,output_limit)
P1.error_map = angle_clip
L1=skeleton.leg(S1, A1, P1, 1, 237, 0)

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
P2=PID(Kp, Ki, Kd, setpoint=270)
P2.output_limits = (-output_limit,output_limit)
P2.error_map = angle_clip
L2=skeleton.leg(S2, A2, P2, -1, 305, 270)

S3=kit.continuous_servo[3]
A3=pulseio.PulseIn(board.A3, maxlen=250, idle_state=True)
P3=PID(Kp, Ki, Kd, setpoint=270)
P3.output_limits = (-output_limit,output_limit)
P3.error_map = angle_clip
L3=skeleton.leg(S3, A3, P3, 1, 235, 90)

S4=kit.servo[4]
S4.set_pulse_width_range(800, 2200)

tail = skeleton.tail(S4)

legs = [L0,L1,L2,L3]

test = robot.robot(legs,tail,frequency=0.5)

test.stop()

test.pid_disengage()

time.sleep(1)

test.pid_latch()

start_time = time.time()
duration = 15
interval = 0.02

for leg in test.legs:
    leg.pid.reset()
start_time = time.monotonic()
while time.monotonic() - start_time < duration :
    test.gait(time.monotonic()-start_time)
    time.sleep(interval)
test.stop()
