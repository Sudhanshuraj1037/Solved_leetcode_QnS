class Solution:
    def commonChars(self, words: List[str]) -> List[str]:
        common = [float('inf')] * 26

        for word in words:
            count = [0] * 26

            for ch in word:
                index = ord(ch) - ord('a')
                count[index] += 1

            for i in range(26):
                common[i] = min(common[i], count[i])

        result = []

        for i in range(26):
            for j in range(common[i]):
                result.append(chr(i + ord('a')))

        return result
