# Direct check of the timer value against each signal rule:
# 0 is Green, exactly 30 is Orange, 31..90 is Red, anything else Invalid.


class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"
