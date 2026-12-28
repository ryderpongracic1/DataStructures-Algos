class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        res = []
        m, n = len(matrix), len(matrix[0])

        # boundaries to traverse
        top = 0 # top row
        right = n - 1 # right col
        bottom = m - 1 # bottom row
        left = 0 # left col


        while left <= right and top <= bottom:
            # traverse L->R on top-row boundary
            for i in range(left, right + 1):
                res.append(matrix[top][i])
            top += 1

            # traverse Top->Bottom on right-col boundary
            for i in range(top, bottom + 1):
                res.append(matrix[i][right])
            right -= 1

            # traverse R->L on bottom-row boundary if a row remains
            if top <= bottom:
                # boundaries may cross during iteration
                for i in range(right, left - 1, -1):
                    res.append(matrix[bottom][i])
                bottom -= 1

            # traverse Bottom->Top on left-col boundary if a col remains
            if left <= right:
                for i in range(bottom, top - 1, -1):
                    res.append(matrix[i][left])
                left += 1   


        return res