class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean = re.sub(r'[^a-zA-Z0-9]', '', s.lower())

        for i in range(len(clean)):
            if clean[i] != clean[len(clean) - i - 1]:
                print(clean[i])
                print(clean[len(clean) - i - 1])
                return False

        return True
        