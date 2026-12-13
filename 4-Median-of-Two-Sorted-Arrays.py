# class Solution(object):
#     def findMedianSortedArrays(self, nums1, nums2):
#         """
#         :type nums1: List[int]
#         :type nums2: List[int]
#         :rtype: float
#         """
#         merged_lists = nums1 + nums2
#         merged_lists.sort()
#         median = None
#         idx = len(merged_lists) // 2
#         if len(merged_lists) % 2 == 0:
#             median = (merged_lists[idx-1] + merged_lists[idx]) / 2
#         else:
#             median = merged_lists[idx]
#         return median
        
# sol = Solution()
# print(sol.findMedianSortedArrays([1,2], [3,4]))
# print(sol.findMedianSortedArrays([1,3], [2]))

class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        A, B = nums1, nums2
        # let's assume array A is longer than B and we operate on the shorter one
        if len(B) > len(A):
            A, B = B, A
        total_len = len(A) + len(B)
        right = total_len // 2
        left = total_len - right
        if len(B) == 1:
            l1 = A[left - 2]
            l2 = B[0]
            r1 = A[left - 1]
            r2 = None
            if l2 < r1 and total_len % 2 == 0:
                median = (max(l2, r1) + r1)/2.0
            elif l2 < r1 and total_len % 2 != 0:
                median = max(l2, r1)
            else:
                median = 
                
        
sol = Solution()
print(sol.findMedianSortedArrays([1,2], [3,4]))
print(sol.findMedianSortedArrays([1,3], [2]))