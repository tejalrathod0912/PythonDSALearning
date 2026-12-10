
'''Given an integer array nums, rotate the array to the right by k steps, where k is non-negative.

 

Example 1:

Input: nums = [1,2,3,4,5,6,7], k = 3
Output: [5,6,7,1,2,3,4]
Explanation:
rotate 1 steps to the right: [7,1,2,3,4,5,6]
rotate 2 steps to the right: [6,7,1,2,3,4,5]
rotate 3 steps to the right: [5,6,7,1,2,3,4]
Example 2:

Input: nums = [-1,-100,3,99], k = 2
Output: [3,99,-1,-100]
Explanation: 
rotate 1 steps to the right: [99,-1,-100,3]
rotate 2 steps to the right: [3,99,-1,-100]
 

Constraints:

1 <= nums.length <= 105
-231 <= nums[i] <= 231 - 1
0 <= k <= 105
 

Follow up:

Try to come up with as many solutions as you can. There are at least three different ways to solve this problem.
Could you do it in-place with O(1) extra space?'''


class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Rotate nums to the right by k steps, modifying nums in-place.

        Time complexity: O(n), where n is the number of elements in nums.
        Space complexity: O(k), for the temporary list containing the last k elements.
        """
        # Reduce k to the equivalent right rotation.
        k = k % len(nums)

        # Copy the final k elements that move to the front.
        n = nums[len(nums) - k:]

        # Remove the final k elements from their original positions.
        del nums[len(nums) - k:]

        # Insert the copied elements at the beginning of nums.
        nums[0:0] = n


# Create a Solution instance.
s = Solution()

# Call rotate with the example inputs.
nums = [1, 2, 3, 4, 5, 6, 7]
s.rotate(nums, 3)
print(nums)

nums = [-1, -100, 3, 99]
s.rotate(nums, 2)
print(nums)



'''
*** reverse sentence ***
class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k%n

        nums.reverse()
        nums[:k]= reversed(nums[:k])
        nums[k:]= reversed(nums[k:])
        return nums
    
'''