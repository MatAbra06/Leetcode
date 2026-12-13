class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        palindrom = ''
        def expand(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left-=1
                right+=1
            return s[left+1:right]
        for i in range(len(s)):
            odd_pal = expand(i, i)
            even_pal = expand(i, i+1)
            if len(odd_pal) >= len(palindrom):
                palindrom = odd_pal
            if len(even_pal) >= len(palindrom):
                palindrom = even_pal
        return palindrom