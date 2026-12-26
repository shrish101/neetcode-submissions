class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        num1 = sorted([ord(char) for char in s])
        num2 = sorted([ord(char) for char in t])

        return num1 == num2