class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        sptr = 0
        ssize = len(s)
        wsize = len(words)

        for i in range(0,wsize):
            word = words[i]
            for j in range(0, len(word)):
                if sptr >= ssize or s[sptr] != word[j]:
                    return False
                sptr += 1
            if sptr == ssize:
                return True

        return False