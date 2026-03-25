import control
import time

class robot:
    def __init__ (self, legs, tail, frequency=0):
        self.legs = legs
        self.tail = tail
        self.frequency = frequency

    def stop (self):
        # Do I want to stop it in a particular position? Maybe
        # Do I want to set speed to 0 and/or check speed if 0
        for leg in self.legs:
            control.set_speed(leg, 0)

    def disengage (self):
        #always in same way
        for leg in self.legs:
            control.nudge(leg, 270) #nudge until in lifted position; about 270 degrees

    def pid_disengage (self,duration=3,interval=0.02): #go for 5 seconds, check every 0.02 secs
        start_time = time.time() #reset time
        self.legs[0].pid.setpoint = 270 #go to raised position
        self.legs[1].pid.setpoint = 270
        self.legs[2].pid.setpoint = 270
        self.legs[3].pid.setpoint = 270
        for leg in self.legs:
            leg.pid.reset() #reset pid controller
        while time.time() - start_time < duration : #while time not complete
            angles = [control.get_position(leg) for leg in self.legs] #get the position for every leg
            if min(angles) < 0: #check for error response (it would send -1)
                pass #do nothing if error
            else:
                pid_vals = [self.legs[i].pid(angles[i]) for i in range(4)] #get pid vals for each leg
                for i in range(4): #for each leg...
                    control.set_speed(self.legs[i],pid_vals[i]) #set the speed based on the pid vals
                #print(time.monotonic(),270,angles[0],pid_vals[0]) # print for testing
            time.sleep (interval) #wait for the interval time
        self.stop() #once complete, stop moving

    def latch (self):
        # Always in same way. Prepare position for starting gait
        control.nudge(self.legs[0], control.get_target (1.0, 0.583, 0))
        control.nudge(self.legs[1], control.get_target (1.0, 0.583, 180))
        control.nudge(self.legs[2], control.get_target (1.0, 0.583, 180))
        control.nudge(self.legs[3], control.get_target (1.0, 0.583, 0))

    def pid_latch(self,duration=3,interval=0.02): #exactly like pid_disengage, except for setpoints
        self.tail.move(70)
        start_time = time.time()
        target_03 = control.get_target (1.0, 0, 0) #go to a single position in the angle measures, at 0.583 into the cycle, where all legs are on tree
        target_12 = control.get_target (1.0, 0, 180) #"", but with a 180 degree shift for alternation
        self.legs[0].pid.setpoint = target_03
        self.legs[1].pid.setpoint = target_12
        self.legs[2].pid.setpoint = target_12
        self.legs[3].pid.setpoint = target_03
        for leg in self.legs:
            leg.pid.reset()
        while time.time() - start_time < duration :
            angles = [control.get_position(leg) for leg in self.legs]
            if min(angles) < 0:
                pass
            else:
                pid_vals = [self.legs[i].pid(angles[i]) for i in range(4)]
                for i in range(4):
                    control.set_speed(self.legs[i],pid_vals[i])
                #print(time.monotonic(),target_03,angles[0],pid_vals[0]) # for testing
            time.sleep (interval)
        self.stop()

    def walk_latch(self,duration=3,interval=0.02): #exactly like pid_disengage, except for setpoints
        self.tail.move(70)
        start_time = time.time()
        target_0 = control.get_walk_target (1.0, 0, self.legs[0].shift) #go to a single position in the angle measures, at 0.583 into the cycle, where all legs are on tree
        target_1 = control.get_walk_target (1.0, 0, self.legs[1].shift) #"", but with a 180 degree shift for alternation
        target_2 = control.get_walk_target (1.0, 0, self.legs[2].shift)
        target_3 = control.get_walk_target (1.0, 0, self.legs[3].shift)
        self.legs[0].pid.setpoint = target_0
        self.legs[1].pid.setpoint = target_1
        self.legs[2].pid.setpoint = target_2
        self.legs[3].pid.setpoint = target_3
        for leg in self.legs:
            leg.pid.reset()
        while time.time() - start_time < duration :
            angles = [control.get_position(leg) for leg in self.legs]
            if min(angles) < 0:
                pass
            else:
                pid_vals = [self.legs[i].pid(angles[i]) for i in range(4)]
                for i in range(4):
                    control.set_speed(self.legs[i],pid_vals[i])
                #print(time.monotonic(),target_03,angles[0],pid_vals[0]) # for testing
            time.sleep (interval)
        self.stop()

    def gait (self, current_time):
        #get target for each leg
        targets = [control.get_target(self.frequency,current_time,leg.shift) for leg in self.legs] #fix
        #update target for each leg
        for i in range(4):
            self.legs[i].pid.setpoint = targets[i]
        #get angle for each leg
        angles = [control.get_position(leg) for leg in self.legs]
        if min(angles) < 0:
            pass
        else:
            #get throttle setting for each leg
            #send throttle setting for each leg
            for i in range(4):
                control.set_speed(self.legs[i],self.legs[i].pid(angles[i]))
        self.tail.move(control.get_tail_target(self.frequency, current_time, shift=0))

    def walk (self, current_time):
        #get target for each leg
        targets = [control.get_walk_target(self.frequency,current_time,leg.shift) for leg in self.legs] #fix
        #update target for each leg
        for i in range(4):
            self.legs[i].pid.setpoint = targets[i]
        #get angle for each leg
        angles = [control.get_position(leg) for leg in self.legs]
        if min(angles) < 0:
            pass
        else:
            #get throttle setting for each leg
            #send throttle setting for each leg
            for i in range(4):
                control.set_speed(self.legs[i],self.legs[i].pid(angles[i]))
        #self.tail.move(control.get_tail_target(self.frequency, current_time, shift=0))

