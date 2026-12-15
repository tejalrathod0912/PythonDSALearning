'''
215. Kth Largest Element in an Array
Given an integer array nums and an integer k, return the kth largest element in the array.

Note that it is the kth largest element in the sorted order, not the kth distinct element.

Can you solve it without sorting?

Example 1:

Input: nums = [3,2,1,5,6,4], k = 2
Output: 5
Example 2:

Input: nums = [3,2,3,1,2,4,5,5,6], k = 4
Output: 4
 
Constraints:

1 <= k <= nums.length <= 105
-104 <= nums[i] <= 104'''


import heapq


class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # Keep only the k largest values in a min heap.
        # Time complexity: O(n log k), since each insertion/removal
        # from a heap of size k takes O(log k).
        # Space complexity: O(k) for the heap.
        stack: list[int] = []

        for num in nums:
            heapq.heappush(stack, num)

            # Remove the smallest value whenever the heap exceeds k.
            if len(stack) > k:
                heapq.heappop(stack)

        # The heap root is the smallest of the k largest values,
        # which is the kth largest value in the array.
        return stack[0]


if __name__ == "__main__":
    solution = Solution()
    nums = [3, 2, 1, 5, 6, 4]
    k = 2

    # Call the solution and print the kth largest element.
    print(solution.findKthLargest(nums, k))  # Expected output: 5
        