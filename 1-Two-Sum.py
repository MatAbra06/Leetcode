#first approach with O(n^2)

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range(len(nums)-1):
            for j in range(i+1, len(nums)):
                if (nums[i] + nums[j]) == target:
                    return [i, j]
                    
# print(Solution().twoSum([2, 7, 11, 15], 9))
# print(Solution().twoSum([3,3], 6))

#second approach with O(n)

class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        seen = {}
        for i in range(len(nums)):
            difference = target - nums[i]
            if difference in seen:
                return [i, seen[difference]]
            seen[nums[i]] = i
            
print(Solution().twoSum([2, 7, 11, 15], 9))
print(Solution().twoSum([3,3], 6))