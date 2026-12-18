class Solution:
    def isPalindrome(self, x: int) -> bool:
        copy = x
        newNumber = 0
        if copy < 0:
            return False
        while copy > 0:
            digit = copy % 10
            copy //= 10
            newNumber = newNumber * 10 + digit
        if newNumber == x: 
            return True
        return False

sol = Solution()
print(sol.isPalindrome(-121))