# stats.py

class RepCounter:
    """
    Counts exercise repetitions based on angle thresholds.
    """
    def __init__(self, down_angle, up_angle):
        self.down_angle = down_angle
        self.up_angle = up_angle
        self.stage = None
        self.reps = 0

    def update(self, angle):
        if angle > self.up_angle:
            self.stage = "up"
        if angle < self.down_angle and self.stage == "up":
            self.stage = "down"
            self.reps += 1
        return self.reps