'''15. 3Sum
Given an integer array nums, return all the triplets [nums[i], nums[j], nums[k]] such that i != j, i != k, and j != k, and nums[i] + nums[j] + nums[k] == 0.

Notice that the solution set must not contain duplicate triplets.

Example 1:

Input: nums = [-1,0,1,2,-1,-4]
Output: [[-1,-1,2],[-1,0,1]]
Explanation: 
nums[0] + nums[1] + nums[2] = (-1) + 0 + 1 = 0.
nums[1] + nums[2] + nums[4] = 0 + 1 + (-1) = 0.
nums[0] + nums[3] + nums[4] = (-1) + 2 + (-1) = 0.
The distinct triplets are [-1,0,1] and [-1,-1,2].
Notice that the order of the output and the order of the triplets does not matter.
Example 2:

Input: nums = [0,1,1]
Output: []
Explanation: The only possible triplet does not sum up to 0.
Example 3:

Input: nums = [0,0,0]
Output: [[0,0,0]]
Explanation: The only possible triplet sums up to 0.
 

Constraints:

3 <= nums.length <= 3000
-105 <= nums[i] <= 105

Time: O(n log n) for sorting + O(n^2) for scanning.
Space: O(n) auxiliary space for the sorting implementation
'''

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Sorting allows the two-pointer search and duplicate removal.
       
        # (the output is not included); in some environments the sort
        # implementation may use O(n) stack/temporary storage.
        result: list[list[int]] = []
        nums.sort()

        for i in range(len(nums)-2):
            # Use i as the fixed value and find the other two values
            # with the two pointers.
            left: int = i+1
            right: int = len(nums) - 1

            # Skip duplicate fixed values to avoid duplicate triplets.
            if i > 0 and left < right and nums[i] == nums[i-1]:
                continue
            
            while left < right:
                total = nums[i] + nums[left] + nums[right]

                # Found a zero-sum triplet: store it, then move past
                # duplicate values on the left so it is not repeated.
                if left < right and total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    left = left + 1

                    while left < right and nums[left] == nums[left-1]:
                        left = left +1
                    
                # The sum is too small, so increase the smaller pointer.
                elif left < right and total < 0:
                    left = left + 1

                    while left < right and nums[left] == nums[left-1]:
                        left = left +1

                # The sum is too large, so decrease the larger pointer.
                else:
                    right = right - 1
                    while left < right and nums[right] == nums[right+1]:
                        right = right -1 
        return result



                

        