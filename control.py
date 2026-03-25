import time
import math as m
duty_min = 0.027 #pulse never gets smaller than this
duty_max = 0.971 #pulse never gets greater than this
slope = 360/(duty_max-duty_min) #uses max and min to calculate full 360 range
shift = 360*duty_min/(duty_max-duty_min) #set y intercept at 0 -> make duty min = 0 degrees
zero_max = 0.115 # upper edge of zero range
zero_min = 0.031 #lower edge of zero range
shoulder_max = 0.356 #solve for actual value
shoulder_min = -0.211 #""
throttle_range = 1-zero_max #set the range between max input (1) and edge of zero plateau (zero_max)
def get_position (leg):
    feedback = leg.feedback #identify feedback pin
    offset = leg.offset
    if len(feedback)>=10: #run angle calculation if enough pulses accumulated
        feedback.pause() #stop taking more measurements
        high_time = 0 #set measure variables to 0
        low_time = 0 #""

        while len(feedback) > 2: #if still a high and low pulse to calculate, run calculation
            high_time += feedback.popleft() #take leftmost pulse from list (high pulse is always first)
            low_time += feedback.popleft() #""

        feedback.clear() #clear feedback to take more measurements
        feedback.resume() #start recording again

        period = high_time + low_time #set total period length
        duty_cycle = high_time/period #use period to calculate duty cycle
        angle=slope*duty_cycle-shift-offset #use linear function of slope (m) and shift (b) in y=mx+b to calculate angle value
        angle*=leg.side
        if angle < 0 :
            angle += 360
        return angle #send away angle measurement
    else: #if less than 10 pulses, do not calculate angle
        return -1 #send impossible value to signal that this didn't run a calculation; angles should always between 0 and 360

def set_speed (leg, speed=0): #define the servo speed function
    servo = leg.servo #servo is a part of the leg
    speed = speed*leg.side #the side (defined by positive or negative) determines speed because of mirrored construction

    if (speed == 0): #check if speed is 0
        servo.throttle = 0.5*(zero_max + zero_min) #send it to the average (middle) of the zero range

    elif (speed > 0): #if positive speed input
        servo.throttle = zero_max + (speed*throttle_range) #adjust for usable min and max of input range
    else: #if negative speed input
        servo.throttle = zero_min + (speed*throttle_range) #adjust for usable min and max of input range

def nudge (leg, target, tolerance=5): #set leg, target value, and tolerance is the range of acceptable angles for the target
    #print("test")
    angle = get_position(leg) #record position
    #print(angle)
    while (abs(angle-target)>tolerance) : #check sin/cos? #if the difference between angle and target is more than acceptable, nudge
        last = angle
        if (last > target): #if last is more than target go backwards
            #print("rev")
            set_speed(leg, -0.025)
        else: #if less than target go forwards
            #print("fwd")
            set_speed(leg, 0.025)
        time.sleep (0.05)
        #set_speed(leg,0)
        angle = -1
        while(angle < 0) : #any negative value signifies an error or incomplete calculation that is unusable
            time.sleep (0.05)
            angle = get_position(leg)
        #print(last,angle,target)
    set_speed(leg,0) #once within tolerance, stop

def get_target (frequency, current_time, shift):
    phase = frequency*current_time+shift/360 #set 1 phase/cycle to a full 360 degrees, starting at some shift
    phase+=0.583 #offset by latch position
    phase -= m.floor(phase) #round down to base integer and take away that integer. If phase < 1, it will round to 0, and take away nothing. If phase > 1, it will round to 1 and take away 1, to reset the phase etc.
    if phase<0.6666: #slow push down: from start to 2/3
        target = 270*phase #speed of push
    else: #fast return back in last 1/3 of cycle
        target = 540*phase-180 #higher slope (540) starting at 180 degrees

    return target #send back target position based on phase time

def get_walk_target (frequency, current_time, shift):
    phase = frequency*current_time+shift/360 #set 1 phase/cycle to a full 360 degrees, starting at some shift
    phase+=0 #offset by latch position
    phase -= m.floor(phase) #round down to base integer and take away that integer. If phase < 1, it will round to 0, and take away nothing. If phase > 1, it will round to 1 and take away 1, to reset the phase etc.
    if phase<0.75: #slow push down: from start to 3/4
        target = 240*phase #speed of push
    else: #fast return back in last 1/4 of cycle
        target = 720*phase-360 #higher slope (540) starting at 180 degrees

    return target #send back target position based on phase time

def get_tail_target (frequency, current_time, shift):
    phase = frequency*current_time+shift/360 #set 1 phase/cycle to a full 360 degrees, starting at some shift
    phase+=0.583 #offset by latch position
    phase -= m.floor(phase)
    if phase < 0.1666:
        return 840*phase

    elif phase < 0.5:
        return 140

    elif phase < 0.6666:
        return -840*(phase-0.5)+140

    else:
        return 0
