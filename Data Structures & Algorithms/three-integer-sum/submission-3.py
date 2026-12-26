class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()

        seen = set()
        result = []

        for i in range(len(nums)):
            target = nums[i]
            if target not in seen:
                l = i + 1
                r = len(nums) - 1
                seen.add(target)
                t = target * -1
                s = set()
                while l < r:
                    add = nums[l] + nums[r]
                    if add == t:
                        if nums[l] not in s and nums[r] not in s:
                            s.add(nums[l])
                            s.add(nums[r])
                            result.append([target, nums[l], nums[r]])
                        r -= 1
                        l += 1

                    elif add < t:
                        l += 1

                    else: 
                        r -= 1

        return result

        