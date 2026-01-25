# Write your code here :-)
class tail:
    #servo pin
    def __init__ (self, servo):
        self.servo = servo

    def move (self, angle):
        self.servo.angle = angle

class leg:
    def __init__ (self, servo, feedback, pid=None, side=1, offset=0, shift=0):
        self.servo = servo
        self.feedback = feedback
        self.pid = pid
        self.side = side
        self.offset = offset
        self.shift = shift

    def move (self, throttle):
        self.servo.throttle = throttle


