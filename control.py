import time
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

def nudge (leg, target, tolerance=5):
    #print("test")
    angle = get_position(leg)
    #print(angle)
    while (abs(angle-target)>tolerance) : #check sin/cos?
        last = angle
        if (last > target):
            #print("rev")
            set_speed(leg, -0.025)
        else:
            #print("fwd")
            set_speed(leg, 0.025)
        time.sleep (0.05)
        #set_speed(leg,0)
        angle = -1
        while(angle < 0) :
            time.sleep (0.05)
            angle = get_position(leg)
        #print(last,angle,target)
    set_speed(leg,0)
