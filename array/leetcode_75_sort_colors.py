'''75. Sort Colors
You are given an array nums with n objects colored red, white, or blue, sort them in-place so that objects of the same color are adjacent, with the colors in the order red, white, and blue.

We will use the integers 0, 1, and 2 to represent the color red, white, and blue, respectively.

You must solve this problem without using the library's sort function.

 

Example 1:

Input: nums = [2,0,2,1,1,0]

Output: [0,0,1,1,2,2]

Explanation:

The array has two 0s, two 1s, and two 2s. Sorting them in-place places all 0s first, then all 1s, then all 2s.

Example 2:

Input: nums = [2,0,1]

Output: [0,1,2]

Explanation:

The array has one each of 0, 1, and 2, arranged in-place in the order 0, 1, 2.

 

Constraints:

n == nums.length
1 <= n <= 300
nums[i] is either 0, 1, or 2.

Time complexity: O(n), where n is the length of nums.
Space complexity: O(1), because the array is sorted in place.
'''

class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        # st marks the next position for 0, mid scans unprocessed values,
        # and ed marks the next position for 2.
        st = 0
        mid = 0
        ed = len(nums)-1

        while (mid <= ed):
            if nums[mid] == 1:
                # 1 belongs in the middle section, so move to the next value.
                mid = mid+1
            elif nums[mid] == 0:
                # Move 0 into the front section; the value swapped from st is
                # already in the correct section (or is nums[mid] itself).
                nums[mid], nums[st] = nums[st], nums[mid]
                mid = mid+1 
                st = st+1
            
            else:
                # Move 2 into the back section. Recheck the swapped-in value
                # because it has not been classified yet.
                nums[mid],nums[ed] = nums[ed], nums[mid]
                ed = ed -1

        return nums


if __name__ == "__main__":
    colors = [2, 0, 2, 1, 1, 0]
    Solution().sortColors(colors)
    print(colors)