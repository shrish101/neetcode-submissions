class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        numbers = {}
        
        for num in nums:
            if num in numbers:
                numbers[num] += 1
            else:
                numbers[num] = 1

        sorted_nums = sorted(numbers, key=numbers.get, reverse=True)

        result = []
        for i in range(k):
            result.append(sorted_nums[i])

        return result