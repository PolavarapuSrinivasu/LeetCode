class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if len(stack) != 0:
                diff = abs(ord(stack[-1]) - ord(ch))
                if diff == 1 or diff == 25:
                    stack.pop()
                    continue
            stack.append(ch)

        if len(stack) == 0:
            return ""
        else:
            return "".join(stack)
        

        