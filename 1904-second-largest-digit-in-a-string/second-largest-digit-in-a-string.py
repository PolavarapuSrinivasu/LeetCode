class Solution:
    def secondHighest(self, s: str) -> int:
        first_max = -1
        second_max = -1

        for ch in s:
            if ch.isalpha():
                continue
            else:
                num = int(ch)
                if first_max == -1:
                    first_max = num

                else:
                    if num > first_max:
                        second_max = first_max
                        first_max = num
                    elif num < first_max and num > second_max:
                        second_max = num

        return second_max
