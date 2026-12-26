class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for n in nums:
            if n in d: 
                d[n] += 1

            else:
                d[n] = 1

        #sort the dictionary
        scores = sorted(d, key=d.get, reverse=True)
        
        result = []
        for i in range(k):
            result.append(scores[i])

        return result



        