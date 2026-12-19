class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        size = len(words)
        new_s = ""

        while i < size:
            new_s += words[i]

            if new_s == s:
                return True

            if len(new_s) > len(s):
                return False

            i += 1

        if new_s == s:
            return True

        else:
            return False


