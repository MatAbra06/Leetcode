class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        answers = [""] * numRows
        idx = 1
        flag = 1
        for i in range(len(s)):
            if numRows == 1 or numRows == len(s):
                return s
            if idx >= numRows:
                flag = -1
            elif idx <= 1:
                flag = 1
            answers[idx-1] += s[i]
            idx += flag
        result = "".join(str for str in answers)

        return result


sol = Solution()
print(sol.convert("ABBEE", 2))