class Solution:
    def findSubstring(self, s: str, words: list[str]) -> list[int]:
        n, k = len(words), len(words[0])
        need = Counter(words)
        ans = []
        for i in range(len(s) - n * k + 1):
            seen = Counter(s[j:j + k]for j in range(i, i + n * k, k))
            if seen == need:
                ans.append(i)
        return ans