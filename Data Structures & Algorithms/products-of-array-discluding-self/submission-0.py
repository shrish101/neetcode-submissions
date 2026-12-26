class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        fwd = [1] * len(nums)
        back = [1] * len(nums)
        result = [1] * len(nums)

        for i in range(1, len(nums)):
            fwd[i] = nums[i-1] * fwd[i-1]

        for j in range(len(nums) - 2, -1, -1):
            back[j] = nums[j+1] * back[j+1]

        for k in range(len(nums)):
            result[k] = fwd[k] * back[k]

        return result


        
        