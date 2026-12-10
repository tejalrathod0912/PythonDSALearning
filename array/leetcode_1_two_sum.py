'''1. Two Sum
You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
You may assume that each input would have exactly one solution, and you may not use the same element twice.
You can return the answer in any order.

Example 1:
Input: nums = [2,7,11,15], target = 9
Output: [0,1]

Explanation:
The sum of nums[0] and nums[1] is 2 + 7 = 9, which equals the target. Therefore, the indices [0, 1] are returned.

Example 2:
Input: nums = [3,2,4], target = 6
Output: [1,2]

Explanation:
The sum of nums[1] and nums[2] is 2 + 4 = 6, which equals the target. Therefore, the indices [1, 2] are returned.

Example 3:
Input: nums = [3,3], target = 6
Output: [0,1]

Explanation:
The sum of nums[0] and nums[1] is 3 + 3 = 6, which equals the target. Therefore, the indices [0, 1] are returned.

Constraints:

2 <= nums.length <= 104
-109 <= nums[i] <= 109
-109 <= target <= 109
Only one valid answer exists.

Time complexity: O(n), where n is the number of elements in nums.
Space complexity: O(n), for the number-to-index dictionary.
'''



class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        """
        Return the indices of the two numbers that add up to target.

        
        """
        # Store each number and its index while searching for complements.
        map_dict: dict[int, int] = {}

        # Check each number once and stop when its complement is found.
        for i, num in enumerate(nums):
            complement = target - num

            if complement in map_dict:
                return [map_dict[complement], i]

            # Save the number so it can match a later element.
            map_dict[num] = i

        # This is reached only if no valid pair exists.
        return []
        

if __name__ == "__main__":
    # Create a Solution instance.
    s = Solution()

    # Call twoSum with the example inputs.
    print(s.twoSum([2, 7, 11, 15], 9))  # Output: [0, 1]
    print(s.twoSum([3, 2, 4], 6))       # Output: [1, 2]
    print(s.twoSum([3, 3], 6))          # Output: [0, 1]