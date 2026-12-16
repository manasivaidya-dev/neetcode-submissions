import math 

class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        #speed = dist/time
        cars = sorted(zip(position, speed), reverse=True)
        time = set()
        max_t = -math.inf
        for pos,spd in cars:
            t = (target - pos)/spd
            if max_t == -math.inf or t > max_t:
                max_t = t
                time.add(t)
        return len(time)
        