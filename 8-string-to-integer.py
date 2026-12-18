class Solution:
    def myAtoi(self, s: str) -> int:
        numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
        MAX_INT = 2**31 - 1  #  2147483647
        MIN_INT = -2**31     # -2147483648
        my_int = 0
        negative = False
        sequence = False
        for i in range(len(s)):
            if s[i] == ' ': 
                if sequence:
                    break
                continue
            elif s[i] == '-':   
                if sequence:
                    break
                sequence = True
                negative = True
            elif s[i] == '+': 
                if sequence:
                    break
                sequence = True
            elif s[i] in numbers:
                sequence = True
                number = numbers.index(s[i])
                if negative:
                    if my_int > -MIN_INT // 10:
                        return MIN_INT
                    elif my_int == -MIN_INT // 10 and number > -MIN_INT % 10:
                        return MIN_INT
                else:
                    if my_int > MAX_INT // 10:
                        return MAX_INT
                    elif my_int == MAX_INT // 10 and number > MAX_INT % 10:
                        return MAX_INT
                my_int = my_int * 10 + number
            else:
                break
        if negative:
            return -my_int
        return my_int

sol = Solution()
print(sol.myAtoi("words and 987"))
print(sol.myAtoi("12.34"))
print(sol.myAtoi(".12"))
print(sol.myAtoi("+-12"))
print(sol.myAtoi("-91283472332"))
print(sol.myAtoi("-42 3"))
print(sol.myAtoi("- 42"))        #  0
print(sol.myAtoi("2147483647"))  #  2147483647
print(sol.myAtoi("2147483648"))  #  2147483647
print(sol.myAtoi("-2147483648")) # -2147483648
print(sol.myAtoi("-2147483649")) # -2147483648