"""Given an m x n matrix, return all elements of the matrix in spiral order.
start at the top row, collect all elements, collect elements in right column, collect elements in bottom row, collect elements in left, and then repeat this process by changing top, right, bottom, and left each time.

TC is O(n*m) because you visit all elements
use a list for the result -> O(n*m) SC
"""


class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        top, bottom, left, right = 0, len(matrix) - 1, 0, len(matrix[0]) - 1

        while top <= bottom and left <= right:
            for i in range(left, right + 1):
                res.append(matrix[top][i])
            top += 1
            if top > bottom:
                return res

            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1
            if right < left:
                return res

            for i in range(right, left - 1, -1):
                res.append(matrix[bottom][i])
            bottom -= 1

            for i in range(bottom, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
        
        return res


                