'''
Given an integer array nums, find the subarray with the largest sum, and return its sum.

 

Example 1:

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
Example 2:

Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.
Example 3:

Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.
 

Constraints:

1 <= nums.length <= 105
-104 <= nums[i] <= 104
 

Follow up: If you have figured out the O(n) solution, try coding another solution using the divide and conquer approach, which is more subtle.

Kadane's algorithm keeps the best subarray sum ending at the current position
and the best sum seen anywhere. A negative running sum cannot help a future
subarray, so it is discarded before adding the next value.

Time complexity: O(n), where n is the number of elements.
Space complexity: O(1).
'''


class Solution:
	def maxSubArray(self, nums: list[int]) -> int:
		# Start with the first value so all-negative arrays are handled correctly.
		current_sum = max_sum = nums[0]
		
		for i in range(1, len(nums)):
			# Drop a negative prefix; starting fresh at nums[i] gives a larger sum.
			if current_sum < 0:
				current_sum = 0
			current_sum += nums[i]
			# Keep track of the largest subarray sum found so far.
			max_sum = max(current_sum, max_sum)
		return max_sum


s = Solution()
print(s.maxSubArray([-2,1,-3,4,-1,2,1,-5,4]))
print(s.maxSubArray([-2,1]))

