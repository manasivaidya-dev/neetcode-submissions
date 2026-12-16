class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r = 0, len(nums)-1
        while l < r - 1:
            mid = (l+r)// 2
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                r = mid
            else:
                l = mid
        if nums[l] == target:
            return l
        elif nums[r] == target:
            return r
        return -1
        