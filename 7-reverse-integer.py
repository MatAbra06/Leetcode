class Solution:
    def reverse(self, x: int) -> int:

        MAX_INT = 2**31 - 1
        MIN_INT = -2**31

        negative = False
        if x < 0:
            negative = True
            x = -x

        new_number = 0
        while x > 0:
            digit = x % 10
            
            if new_number < MIN_INT or new_number > MAX_INT:
                return 0

            if new_number > MAX_INT // 10:
                return 0

            if new_number == MAX_INT // 10 and digit > MAX_INT % 10:
                return 0

            if new_number < MIN_INT // 10: 
                return 0

            if new_number == MIN_INT and digit < MIN_INT % 10:
                return 0
            
            new_number = new_number * 10 + x % 10
            x //= 10

        if negative:
            return -new_number
        return new_number


sol = Solution()
print(sol.reverse(-1855))