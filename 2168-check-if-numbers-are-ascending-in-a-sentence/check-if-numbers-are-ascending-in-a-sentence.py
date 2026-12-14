import re

class Solution:
    def areNumbersAscending(self, s: str) -> bool:
        numbers = re.findall(r'\d+', s)

        i = 0

        while i < len(numbers) - 1:

            if int(numbers[i]) >= int(numbers[i+1]):
                return False

            i += 1

        return True