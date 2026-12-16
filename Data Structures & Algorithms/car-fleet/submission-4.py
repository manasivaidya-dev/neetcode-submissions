import math 

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #speed = dist/time
        #position matters so much and sorting by it helps so much bc speed only matters until the car catches up!!! So you want to find out what is leading at t=0 and if something is set to finish at the same time/ before it then it gets added to the fleet
        cars = sorted(zip(position, speed), reverse=True)
        time = set()
        max_t = -math.inf
        for pos,spd in cars:
            t = (target - pos)/spd
            if max_t == -math.inf or t > max_t:
                max_t = t
                time.add(t)
        return len(time)
        