# SPDX-FileCopyrightText: 2021 ladyada for Adafruit Industries
# SPDX-License-Identifier: MIT

"""Simple test for a standard servo on channel 0 and a continuous rotation servo on channel 1."""
import board
import time
import pulseio
from adafruit_servokit import ServoKit
import skeleton
import control
# Set channels to the number of servo channels on your kit.
# 8 for FeatherWing, 16 for Shield/HAT/Bonnet.
kit = ServoKit(channels=8)

S2=kit.continuous_servo[2]
A2=pulseio.PulseIn(board.A2, maxlen=250, idle_state=True)
L2=skeleton.leg(S2, A2)


def calibrate(leg, throttle=0, t_inc = 0.01, interval=5) :
    print("starting calibration at throttle = %g"%throttle)
    elapsed = 0

    leg.servo.throttle=throttle
    time.sleep(0.5) #wait for servo to accelerate
    zero_time=time.monotonic()
    while (elapsed < interval):
        time.sleep(t_inc)
        current_t = time.monotonic()
        current_angle = control.get_position(leg)
        print("%g, %g"%(time.monotonic() - zero_time, current_angle))
        elapsed += t_inc

    leg.servo.throttle = 0.08

def L2_default(throttle) :
    calibrate(L2,throttle)


