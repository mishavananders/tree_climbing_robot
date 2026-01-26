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

    def latch (self):
        # Always in same way. Prepare position for starting gait
        control.nudge(self.legs[0], control.get_target (1.0, 0.583, 0))
        control.nudge(self.legs[1], control.get_target (1.0, 0.583, 180))
        control.nudge(self.legs[2], control.get_target (1.0, 0.583, 180))
        control.nudge(self.legs[3], control.get_target (1.0, 0.583, 0))

    def pid_latch(self):
        start_time = time.time()
        target_03 = control.get_target (1.0, 0.583, 0)
        target_12 = control.get_target (1.0, 0.583, 180)
        self.legs[0].pid.setpoint = target_03
        self.legs[1].pid.setpoint = target_12
        self.legs[2].pid.setpoint = target_12
        self.legs[3].pid.setpoint = target_03
        for leg in self.legs:
            leg.pid.reset()
        while time.time() - start_time < 5 :
            angles = [control.get_position(leg) for leg in self.legs]
            if min(angles) < 0:
                pass
            else:
                pid_vals = [self.legs[i].pid(angles[i]) for i in range(4)]
                for i in range(4):
                    control.set_speed(self.legs[i],pid_vals[i])
                print(target_03,angles[0],pid_vals[0])
            time.sleep (0.02)
        self.stop()

    def gait (self, current_time):
        #get target for each leg
        targets = [control.get_target(self.frequency,current_time,leg.shift) for leg in self.legs] #fix
        #update target for each leg
        for i in range(4):
            self.legs[i].pid.setpoint = targets[i]
        #get angle for each leg
        angles = [control.get_position(leg) for leg in self.legs]
        #get throttle setting for each leg
        for i in range(4):
            control.set_speed(self.legs[i],self.legs[i].pid(angles[i]))
        #send throttle setting for each leg
