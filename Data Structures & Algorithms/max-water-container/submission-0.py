class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1

        currMax = 0

        while l < r:
            res = (r-l) * (min(heights[r], heights[l]))
            if heights[l] < heights[r]:
                l += 1

            else: 
                r -= 1

            if res > currMax:
                currMax = res
            
        return currMax
            

        