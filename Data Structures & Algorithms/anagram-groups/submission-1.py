class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = {}

        for word in strs:
            sortWord = ''.join(sorted(word))
            if sortWord in d:
                d[sortWord].append(word)

            else:
                d[sortWord] = [word]
        
        result = []
        for key, value in d.items():
            result.append(value)
        
        return result