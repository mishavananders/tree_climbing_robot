# Write your code here :-)
class tail:
    #servo pin
    def __init__ (self, servo):
        self.servo = servo

    def move (self, angle):
        self.servo.angle = angle

class leg:
    def __init__ (self, servo, feedback, side=1, offset=0):
        self.servo = servo
        self.feedback = feedback
        self.side = side
        self.offset = offset
    def move (self, throttle):
        self.servo.throttle = throttle


