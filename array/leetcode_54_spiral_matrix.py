'''
Given an m x n matrix, return all elements of the matrix in spiral order.

 

Example 1:


Input: matrix = [[1,2,3],[4,5,6],[7,8,9]]
Output: [1,2,3,6,9,8,7,4,5]
Example 2:


Input: matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12]]
Output: [1,2,3,4,8,12,11,10,9,5,6,7]
 

Constraints:

m == matrix.length
n == matrix[i].length
1 <= m, n <= 10
-100 <= matrix[i][j] <= 100'''


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        """
        Return the matrix elements in clockwise spiral order.

        Time complexity: O(m * n), where m is the number of rows and n is
        the number of columns. Every matrix element is visited once.
        Space complexity: O(1) auxiliary space, excluding the returned result.

        Called functions:
            len() - gets the matrix dimensions.
            range() - creates each row or column traversal range.
            list.append() - adds visited elements to the result.
        """
        # A matrix with no rows or no columns contains no elements to return.
        if not matrix or not matrix[0]:
            return []

        # Initialize boundaries for the unvisited portion of the matrix.
        left = 0
        right = len(matrix[0]) - 1
        top = 0
        bottom = len(matrix) - 1
        result: list[int] = []

        while left <= right and top <= bottom:
            # Traverse the top row from left to right.
            for i in range(left, right + 1):
                result.append(matrix[top][i])
            top += 1

            # Traverse the right column from top to bottom.
            for j in range(top, bottom + 1):
                result.append(matrix[j][right])
            right -= 1

            # Stop when the top/right traversal has consumed the remaining matrix.
            if not (left <= right and top <= bottom):
                break

            # Traverse the bottom row from right to left.
            for k in range(right, left - 1, -1):
                result.append(matrix[bottom][k])
            bottom -= 1

            # Traverse the left column from bottom to top.
            for l in range(bottom, top - 1, -1):
                result.append(matrix[l][left])
            left += 1

        return result


# Create a Solution instance.
s = Solution()

# Call spiralOrder with the example matrices.
print(s.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(s.spiralOrder([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]))
