class Solution:

    def encode(self, strs: List[str]) -> str:
        w = ""
        for word in strs:
            w += str(len(word)) + '#' + word

        return w


    def decode(self, s: str) -> List[str]:
        num = ""
        result = []
        i = 0
        while i < len(s):
            if s[i] == "#":
                word = ""
                for j in range(i + 1, i + 1 + int(num)):
                    word += s[j]

                result.append(word)
                i += 1 + int(num)
                num = ""
                continue

            num += s[i]
            i += 1

        return result
            

