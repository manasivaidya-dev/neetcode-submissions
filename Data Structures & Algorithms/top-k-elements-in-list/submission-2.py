import math
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for num in nums:
            if num not in num_to_count:
                num_to_count[num] = 1
            else:
                num_to_count[num] += 1
        answer = []
        while k > 0:
            max_num = -math.inf
            for num, count in num_to_count.items():
                if max_num == -math.inf:
                    max_num = num
                elif num_to_count[max_num] < count:
                    max_num = num
            answer.append(max_num)
            num_to_count[max_num] = -math.inf
            k -= 1
        
        return answer

        



        