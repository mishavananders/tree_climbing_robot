import control
class robot:
    def __init__ (self, legs, tail):
        self.legs = legs
        self.tail = tail
        self.speed = 0

    def stop (self):
        # Do I want to stop it in a particular position? Maybe
        # Do I want to set speed to 0 and/or check speed if 0
        for leg in self.legs:
            control.set_speed(leg, 0)

    def disengage (self):
        #always in same way
        for leg in self.legs:
            control.nudge(leg, 270)

    def latch (self):
        # Always in same way. Prepare position for starting gait
        pass

    def gait (self, speed):
        #always start in the same way
        self.speed = speed
        for leg in self.legs:
            control.set_speed(leg, speed)


