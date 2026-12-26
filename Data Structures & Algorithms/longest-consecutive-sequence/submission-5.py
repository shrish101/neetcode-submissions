class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Just find consecutive from starts
        start = []
        numset = set(nums)
        for n in numset:
            if n-1 not in numset:
                start.append(n)

        if nums == []:
            return 0

        # From each start we looking at how much its +1 exists
        curr_max = 1
        for s in start:
            count = 1
            curr = s
            while 1:
                if curr + 1 in numset:
                    curr += 1
                    count += 1

                else:
                    if count > curr_max:
                        curr_max = count

                    break

        return curr_max


        
        