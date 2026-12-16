import math
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l,r = 0,len(numbers) -1
        ans = []
        while l < r:
            num = numbers[l] + numbers[r]
            if num > target:
                r -= 1
            elif num < target:
                l += 1
            else:
                ans = [l+1,r+1]
                break
        return ans


        