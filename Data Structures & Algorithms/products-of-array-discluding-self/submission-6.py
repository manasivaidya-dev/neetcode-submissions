class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #solving for the positive, non-zero case first
        forward = []
        curr = 1
        for num in nums:
            curr *= num
            forward.append(curr)
        #print(forward)
        
        backward = [0] * len(nums)
        curr = 1
        for i in range(len(nums)-1, -1, -1):
            curr *= nums[i]
            backward[i] = curr
        #print(backward)

        curr = 1
        ans = [0] * len(nums)
        for i in range(len(nums)-1, -1, -1):
                curr = 1
                if i > 0:
                    curr *= forward[i-1]
                if i < len(nums) - 1:
                    curr *= backward[i+1]
                ans[i] = curr


        #print(ans)
        return ans

        