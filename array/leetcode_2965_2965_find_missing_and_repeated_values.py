'''2965. Find Missing and Repeated Values
You are given a 0-indexed 2D integer matrix grid of size n * n with values in the range [1, n2]. Each integer appears exactly once except a which appears twice and b which is missing. The task is to find the repeating and missing numbers a and b.

Return a 0-indexed integer array ans of size 2 where ans[0] equals to a and ans[1] equals to b.

 

Example 1:

Input: grid = [[1,3],[2,2]]
Output: [2,4]
Explanation: Number 2 is repeated and number 4 is missing so the answer is [2,4].
Example 2:

Input: grid = [[9,1,7],[8,9,2],[3,4,6]]
Output: [9,5]
Explanation: Number 9 is repeated and number 5 is missing so the answer is [9,5].
 

Constraints:

2 <= n == grid.length == grid[i].length <= 50
1 <= grid[i][j] <= n * n
For all x that 1 <= x <= n * n there is exactly one x that is not equal to any of the grid members.
For all x that 1 <= x <= n * n there is exactly one x that is equal to exactly two of the grid members.
For all x that 1 <= x <= n * n except two of them there is exactly one pair of i, j that 0 <= i, j <= n - 1 and grid[i][j] == x.


'''


class Solution:
    def findMissingAndRepeatedValues(self, grid: list[list[int]]) -> list[int]:
        # Time complexity: O(n^2), where n is the grid dimension.
        # Space complexity: O(n^2) for the boolean tracking array.

        row: int = len(grid)
        col: int = len(grid[0])
        missing: list[int] = []

        # Track whether each value in the range [1, row * col] appeared.
        track = [False] * ((row * col) + 1)

        # Scan every cell in the grid exactly once.
        for ro in range(len(grid)):
            for col in range(len(grid[0])):
                var = grid[ro][col]

                # A second occurrence means this value is repeated.
                if track[var]:
                    missing.append(var)
                else:
                    track[var] = True

        # The first value that was never marked is the missing value.
        missing.append(track[1:].index(False)+1)
        return missing

if __name__ == "__main__":
    solution = Solution()
    example_grid1 = [[1, 3], [2, 2]]
    print(solution.findMissingAndRepeatedValues(example_grid1))  # Expected output: [2, 4]

    example_grid2 = [[9, 1, 7], [8, 9, 2], [3, 4, 6]]
    print(solution.findMissingAndRepeatedValues(example_grid2))  # Expected output: [9, 5]
    

'''

1+2+3+...+n = n(n+1)/2
1^2+2^2+3^2+...+n^2 = n(n+1)(2n+1)/6

expected - actual = diff
expected^2 - actual^2 = diff2
expected^2 - actual^2 = (expected - actual)(expected + actual) = diff
expected + actual = diff2 / diff

class Solution:
    def findMissingAndRepeatedValues(self, grid: List[list[int]]) -> List[int]:
        
        n: int = len(grid)*len(grid[0])
        expected2:int = n*(n+1)*(2*n + 1)//6
        actual2:int = 0

        expected: int = n*(n+1)//2
        actual: int = 0

        for row in grid:
            for col in row:
                actual += col
                actual2 +=col*col
        
        sqr_diff:int = expected2 - actual2
        exp_act_diff:int = expected - actual 

        exp_act_plus:int = sqr_diff//exp_act_diff

        missing : int = (exp_act_diff + exp_act_plus)//2
        repeating : int= missing- (exp_act_diff)

        return [repeating,missing]

'''
    

        